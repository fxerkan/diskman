"""Disk çöpü self-check: harici diskin .Trash'i temizlikte görünür, çöpe 'taşı' kalıcı siler.  python3 tests/test_trash.py"""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cleaner as C

vol = tempfile.mkdtemp()
C.volume_roots = lambda: [vol]
t = vol + "/.Trash"
os.makedirs(t + "/old")
open(t + "/old/f.bin", "wb").write(b"x" * 10)
c0 = C.load_conf(); c0["auto"]["trash_days"] = 0
assert t in [i["path"] for i in C.group_items("trash", c0)]
C.run_item({"path": t, "action": "contents"}, "trash", lambda p: p)  # mode=trash bile olsa kalıcı silmeli
assert os.listdir(t) == [], os.listdir(t)
assert C.is_trash(t) and C.is_trash(t + "/x") and not C.is_trash(vol + "/Trash")
print("ok")

# çöpe taşı → listede asıl yeriyle görünür → geri al
src = vol + "/movies/a.mkv"
os.makedirs(os.path.dirname(src)); open(src, "wb").write(b"m")
C._trash_for = lambda p: t
C.to_trash(src)
e = [x for x in C.trash_entries() if x["name"] == "a.mkv"][0]
assert e["orig"] == src and not os.path.exists(src)
assert C.restore(e["path"]) == src and os.path.exists(src) and not [x for x in C.trash_entries() if x["trash"] == t]
# auto-clean yaş filtresi: yeni öğe 30 günde temizlenmez, 0 günde tüm çöp
C.to_trash(src)
conf = C.load_conf(); conf["auto"]["trash_days"] = 30
assert not [i for i in C.group_items("trash", conf) if i["path"].startswith(t)]
conf["auto"]["trash_days"] = 0
assert [i["action"] for i in C.group_items("trash", conf) if i["path"] == t] == ["contents"]
print("restore ok")
