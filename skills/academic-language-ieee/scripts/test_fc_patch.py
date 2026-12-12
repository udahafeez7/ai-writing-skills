"""Run the five checks every patch gets before it touches a manuscript: apply, repeat (same hash), reverse order,
CRLF kept, and one changed old text aborts without writing. Usage: python test_fc_patch.py"""
import hashlib, os, shutil, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fc_patch

PAIRS = [("analysed the data and the model", "analyzed the data and the model"),
         ("a list of red, green and blue", "a list of red, green, and blue")]
BASE = "We analysed the data and the model.\nHere is a list of red, green and blue.\n"
h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()

def fresh(d, name, text=BASE, nl="\n"):
    p = os.path.join(d, name); open(p, "wb").write(text.replace("\n", nl).encode()); return p

with tempfile.TemporaryDirectory() as d:
    p = fresh(d, "a.tex"); fc_patch.apply(p, PAIRS, "t", quiet=True); h1 = h(p)
    assert b"analyzed" in open(p, "rb").read() and b"green, and blue" in open(p, "rb").read(); print("1 apply            ok")
    fc_patch.apply(p, PAIRS, "t", quiet=True); assert h(p) == h1; print("2 repeat same hash ok")
    q = fresh(d, "b.tex"); fc_patch.apply(q, PAIRS[::-1], "t", quiet=True); assert h(q) == h1; print("3 reverse order    ok")
    r = fresh(d, "c.tex", nl="\r\n"); fc_patch.apply(r, PAIRS, "t", quiet=True)
    raw = open(r, "rb").read(); assert raw.count(b"\r\n") == 2 and raw.count(b"\n") == 2; print("4 CRLF preserved   ok")
    s = fresh(d, "d.tex"); before = h(s)
    try: fc_patch.apply(s, [PAIRS[0], ("a list of red, green and PINK", "x")], "t", quiet=True); raise AssertionError("should have aborted")
    except SystemExit: pass
    assert h(s) == before and not os.path.exists(s + ".pre-t.bak"); print("5 bad pair aborts, file untouched ok")
print("all five passed")
