#!/usr/bin/env python3
import sys, zipfile, json, hashlib, os

v = sys.argv[1]
report = {}
with zipfile.ZipFile(v) as z:
    report["zip_bad_member"] = z.testzip()
    names = z.namelist()
    report["members"] = names
    manifest = json.loads(z.read("manifest.json"))
    report["manifest"] = manifest
    assert manifest.get("kind") == "waydroid", "not waydroid kind"
    assert "system.img" in names, "missing system.img"
    assert "vendor.img" in names, "missing vendor.img"
    for n in ("system.img", "vendor.img"):
        h = hashlib.sha256()
        with z.open(n) as f:
            while True:
                b = f.read(4 * 1024 * 1024)
                if not b:
                    break
                h.update(b)
        got = h.hexdigest()
        exp = (manifest.get("sha256") or {}).get(n)
        report[n + "_sha256"] = got
        report[n + "_manifest_sha256"] = exp
        assert got == exp, f"{n} checksum mismatch"
    for n in ("system.img", "vendor.img"):
        with z.open(n) as f, open(n, "wb") as out:
            while True:
                b = f.read(4 * 1024 * 1024)
                if not b:
                    break
                out.write(b)
        report[n + "_size"] = os.path.getsize(n)
report["manifest_and_hashes_ok"] = True
print(json.dumps(report, indent=2, ensure_ascii=False))
