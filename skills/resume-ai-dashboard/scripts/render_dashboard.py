#!/usr/bin/env python3
"""Render scores.json (from score.py, with 'rewrite' and 'gaps' filled in) to one HTML file.

Usage:  python render_dashboard.py scores.json --out dashboard.html [--title "Judul"]
The page is self-contained (no external requests). All resume text is inserted with
textContent, never as HTML, because resumes are untrusted input.
"""
import argparse, json

HTML = r"""<!doctype html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
:root{--bg:#f6f7f4;--card:#fff;--ink:#1f2933;--mid:#5b6770;--line:#e1e5de;--green:#3b871c;--amber:#c98a1b;--red:#c4533b;--hit:#fff1c9;--chip:#eef2ea}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#14181a;--card:#1c2124;--ink:#e8ecef;--mid:#9aa6ad;--line:#2b3236;--green:#6cc04a;--amber:#e3a83b;--red:#e07a62;--hit:#4a3d12;--chip:#252c30}}
:root[data-theme=dark]{--bg:#14181a;--card:#1c2124;--ink:#e8ecef;--mid:#9aa6ad;--line:#2b3236;--green:#6cc04a;--amber:#e3a83b;--red:#e07a62;--hit:#4a3d12;--chip:#252c30}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
.wrap{max-width:980px;margin:0 auto;padding:20px 16px 48px}
h1{font-size:22px;margin:0 0 4px}.sub{color:var(--mid);margin:0 0 14px}
.note{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--amber);border-radius:8px;padding:10px 14px;margin:0 0 16px;font-size:13.5px;color:var(--mid)}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:16px}
.tile{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px}.tile b{display:block;font-size:26px;line-height:1.1}.tile span{color:var(--mid);font-size:13px}
.row{background:var(--card);border:1px solid var(--line);border-radius:10px;margin-bottom:10px;overflow:hidden}
.row>summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(120px,2fr) 70px 90px;gap:12px;align-items:center;padding:12px 14px}
.row>summary::-webkit-details-marker{display:none}
.name{font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.bar{height:10px;background:var(--line);border-radius:6px;overflow:hidden}.bar i{display:block;height:100%;border-radius:6px}
.pct{font-weight:700;text-align:right;font-variant-numeric:tabular-nums}
.badge{font-size:12px;font-weight:600;border-radius:999px;padding:2px 10px;text-align:center;border:1px solid currentColor}
.tinggi{color:var(--red)}.sedang{color:var(--amber)}.rendah{color:var(--green)}.pendek{color:var(--mid)}
.body{padding:4px 14px 16px;border-top:1px solid var(--line)}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media (max-width:720px){.cols{grid-template-columns:1fr}.row>summary{grid-template-columns:1fr 70px;grid-template-areas:"n p" "b b" "g g"}.row>summary .name{grid-area:n}.row>summary .bar{grid-area:b}.row>summary .pct{grid-area:p}.row>summary .badge{grid-area:g;justify-self:start}}
h3{font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:var(--mid);margin:14px 0 6px}
.orig{white-space:pre-wrap;background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:10px;max-height:300px;overflow:auto;font-size:14px}
mark{background:var(--hit);color:inherit;border-radius:3px;padding:0 1px}
textarea{width:100%;min-height:200px;resize:vertical;border:1px solid var(--line);border-radius:8px;padding:10px;background:var(--card);color:var(--ink);font-size:14px;line-height:1.5;font-family:inherit}
.chips{display:flex;flex-wrap:wrap;gap:6px}.chip{background:var(--chip);border-radius:999px;padding:2px 10px;font-size:12.5px}
button{font:inherit;font-size:14px;font-weight:600;color:#fff;background:var(--green);border:0;border-radius:8px;padding:8px 14px;cursor:pointer;margin-top:8px}
button:focus-visible,summary:focus-visible{outline:3px solid var(--amber);outline-offset:2px}
.ok{color:var(--green);font-size:13px;margin-left:8px}.empty{color:var(--mid);font-style:italic}
ul{margin:6px 0 0;padding-left:20px}
</style></head><body><div class="wrap">
<h1>__TITLE__</h1>
<p class="sub" id="sub"></p>
<div class="note"><b>Cara membaca.</b> Persen di sini adalah <b>indeks kepadatan pola</b> (0 sampai 100), bukan peluang bahwa resume ditulis AI. Pola bisa muncul pada penulis manusia, dan detektor mana pun bisa salah. Pakai sebagai penanda bagian yang perlu disunting, bukan sebagai bukti.</div>
<div class="tiles" id="tiles"></div>
<div id="list"></div>
</div>
<script id="data" type="application/json">__DATA__</script>
<script>
const D=JSON.parse(document.getElementById('data').textContent);
const R=D.resumes.slice().sort((a,b)=>b.score-a.score);
const $=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const cls=b=>b==='tinggi'?'tinggi':b==='sedang'?'sedang':b==='rendah'?'rendah':'pendek';
const col=b=>b==='tinggi'?'var(--red)':b==='sedang'?'var(--amber)':b==='rendah'?'var(--green)':'var(--mid)';
const avg=R.length?Math.round(R.reduce((s,r)=>s+r.score,0)/R.length):0;
document.getElementById('sub').textContent=R.length+' resume, diurutkan dari indeks tertinggi.';
const tiles=document.getElementById('tiles');
[[R.length,'resume diperiksa'],[avg+'%','rata-rata indeks'],[R.filter(r=>r.band==='tinggi').length,'indeks tinggi (55 ke atas)'],[R.filter(r=>r.rewrite&&r.rewrite.trim()).length,'perbaikan siap salin']].forEach(([n,l])=>{const t=$('div','tile');t.append($('b',null,n),$('span',null,l));tiles.append(t)});
function highlight(text,hits){
  const box=$('div','orig');let pos=0;const hs=hits.slice().sort((a,b)=>a.start-b.start);
  hs.forEach(h=>{if(h.end<=h.start||h.start<pos)return;box.append(document.createTextNode(text.slice(pos,h.start)));const m=$('mark',null,text.slice(h.start,h.end));m.title=h.label;box.append(m);pos=h.end});
  box.append(document.createTextNode(text.slice(pos)));return box}
async function copy(txt,ta,ok){
  try{await navigator.clipboard.writeText(txt)}catch(e){ta.removeAttribute('readonly');ta.select();try{document.execCommand('copy')}catch(_){ }ta.setAttribute('readonly','')}
  ok.textContent='Tersalin';setTimeout(()=>ok.textContent='',1800)}
const list=document.getElementById('list');
R.forEach(r=>{
  const d=document.createElement('details');d.className='row';
  const s=document.createElement('summary');
  const bar=$('div','bar');const i=document.createElement('i');i.style.width=r.score+'%';i.style.background=col(r.band);bar.append(i);
  s.append($('span','name',r.name),bar,$('span','pct',r.score+'%'),$('span','badge '+cls(r.band),r.band));d.append(s);
  const b=$('div','body');const c=$('div','cols');
  const L=$('div');L.append($('h3',null,'Teks asli, pola ditandai'),highlight(r.text,r.hits));
  const fam={};r.hits.forEach(h=>fam[h.label]=(fam[h.label]||0)+1);
  const ch=$('div','chips');Object.entries(fam).forEach(([k,v])=>ch.append($('span','chip',k+' x'+v)));
  L.append($('h3',null,'Pola yang ditemukan'));
  if(r.hits.length)L.append(ch);else L.append($('p','empty','Tidak ada pola yang cocok.'));
  const sp=r.specifics||{};L.append($('h3',null,'Isi spesifik (bukti pembanding)'),$('p',null,(sp.angka||0)+' angka, '+(sp.nama||0)+' nama, '+(sp.alat||0)+' alat atau teknologi, '+(sp.suara||0)+' tanda suara penulis (kutipan, tanda kurung, pertanyaan, pendapat), dari '+r.words+' kata.'));
  const Rr=$('div');Rr.append($('h3',null,'Perbaikan siap salin'));
  if(r.rewrite&&r.rewrite.trim()){
    const ta=document.createElement('textarea');ta.readOnly=true;ta.value=r.rewrite;ta.setAttribute('aria-label','Perbaikan untuk '+r.name);Rr.append(ta);
    const btn=$('button',null,'Salin perbaikan');const ok=$('span','ok');btn.onclick=()=>copy(r.rewrite,ta,ok);Rr.append(btn,ok);
  }else Rr.append($('p','empty','Perbaikan belum dibuat. Minta Claude menulis perbaikan untuk resume ini.'));
  if(r.gaps&&r.gaps.length){Rr.append($('h3',null,'Yang perlu Anda isi sendiri'));const u=document.createElement('ul');r.gaps.forEach(g=>u.append($('li',null,g)));Rr.append(u)}
  c.append(L,Rr);b.append(c);d.append(b);list.append(d)});
if(R.length&&R[0])list.firstElementChild.open=true;
</script></body></html>"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scores"); ap.add_argument("--out", default="dashboard.html"); ap.add_argument("--title", default="Dashboard indikasi pola AI pada resume")
    a = ap.parse_args()
    data = json.load(open(a.scores, encoding="utf-8"))
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/").replace("<!--", "<\\!--")
    title = a.title.replace("&", "&amp;").replace("<", "&lt;")
    open(a.out, "w", encoding="utf-8").write(HTML.replace("__TITLE__", title).replace("__DATA__", blob))
    print("ditulis:", a.out)

if __name__ == "__main__":
    main()
