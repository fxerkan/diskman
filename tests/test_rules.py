"""Yeni öneri kuralları self-check: eski tmp klasörü, Claude Code batch oturumları, gradle build, okunamayan çöp,
DrivePinner gibi senkron önbelleklerine dokunmama.  python3 tests/test_rules.py"""
import os, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cleaner as C

home = tempfile.mkdtemp()
C.HOME, C.TRASH, C.volume_roots = home, home + "/.Trash", lambda: []
C.WALK_SKIP = {C.H(p) for p in ("Library", ".cache", ".Trash")}
C.du = lambda p: 600 << 20  # boyut eşiklerini geç (gerçek 600 MB yazmadan)
old = time.time() - 40 * 86400


def mk(rel, n=1, age=old):
    d = C.H(rel)
    os.makedirs(d, exist_ok=True)
    for i in range(n):
        f = f"{d}/{i}.jsonl"
        open(f, "w").close()
        os.utime(f, (age, age))
    return d


tmp = mk(".cache/mat-rag-tmp2")
fresh_tmp = mk(".cache/x-tmp", age=time.time())
not_tmp = mk(".cache/template-engine", age=time.time())
batch = mk(".claude/projects/-imgaudit", 600)
gradle = mk("repo/app/build")
open(C.H("repo/app/build.gradle"), "w").close()
for p in (C.H("repo/app/build.gradle"), C.H("repo/app")):
    os.utime(p, (old, old))
plain_build = mk("site/build")  # build.gradle yok → dev artifact değil
keep = mk("Library/Caches/DrivePinner")
other = mk("Library/Caches/Huawei")
os.makedirs(C.TRASH); os.chmod(C.TRASH, 0)

conf = C.load_conf()
s = {x["path"]: x for x in C.suggestions([], conf)}
os.chmod(C.TRASH, 0o755)
assert s[tmp]["confidence"] == "high", s.get(tmp)
assert fresh_tmp not in s and not_tmp not in s
assert s[batch]["confidence"] == "high" and "600 sessions" in s[batch]["reason"]
assert gradle in s and plain_build not in s
assert keep not in s and other in s
assert s[C.TRASH]["action"] == "info"
assert C.TMP_NAME.search("mat-rag-tmp-A") and not C.TMP_NAME.search("templates")
print("ok")
