"""Fail-closed exact-text patching used for every file change in this project.
Rules: each old string must occur exactly once (or its new text must already be present exactly once, meaning applied);
nothing is written unless every pair is in a known state; a second run leaves the hash unchanged; a backup
<file>.pre-<tag>.bak is made once, before the first application; CRLF files keep CRLF."""
import hashlib, os, shutil, sys

def _sha(b): return hashlib.sha256(b).hexdigest()

def apply(path, pairs, tag, dry=False, quiet=False):
    raw = open(path, "rb").read().decode("utf-8")
    crlf = "\r\n" in raw
    conv = (lambda s: s.replace("\r\n", "\n").replace("\n", "\r\n")) if crlf else (lambda s: s)
    state = []
    for i, (old, new) in enumerate(pairs):
        old, new = conv(old), conv(new)
        if old in new:
            raise SystemExit("design error in pair %d: old text is contained in new text, patch would not be idempotent" % i)
        co, cn = raw.count(old), raw.count(new)
        if co == 1 and cn == 0: state.append("todo")
        elif co == 0 and cn == 1: state.append("done")
        else:
            raise SystemExit("ABORT pair %d: old found %d times, new found %d times; nothing written (%s)" % (i, co, cn, old[:70].replace("\n", " ")))
    if all(s == "done" for s in state):
        if not quiet: print("[%s] already applied, hash unchanged %s" % (tag, _sha(raw.encode())[:12]))
        return "noop"
    out = raw
    for (old, new), s in zip(pairs, state):
        if s == "todo": out = out.replace(conv(old), conv(new))
    if dry: return out
    bak = "%s.pre-%s.bak" % (path, tag)
    if not os.path.exists(bak): shutil.copy2(path, bak)
    open(path, "wb").write(out.encode("utf-8"))
    if not quiet: print("[%s] applied %d of %d pairs, new hash %s" % (tag, state.count("todo"), len(pairs), _sha(out.encode())[:12]))
    return "applied"
