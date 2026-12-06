import pathlib
for p in pathlib.Path(".").rglob("test_*.py"):
    p.write_bytes(p.read_bytes().replace(b"\xef\xbb\xbf", b""))
    print("cleaned", p)
