"""Repack the original APK for armeabi-v7a: keep everything (dex untouched),
drop lib/arm64-v8a + META-INF, add the armeabi-v7a libs, then sign separately.

Usage: python rebuild_apk.py <original.apk> <armeabi-v7a lib dir> <out.apk>
"""
import os
import sys
import zipfile


def main() -> None:
    src, stage, out = sys.argv[1], sys.argv[2], sys.argv[3]
    zin = zipfile.ZipFile(src)
    libmethod = next(i.compress_type for i in zin.infolist() if i.filename.startswith("lib/arm64-v8a/"))
    libs = sorted(f for f in os.listdir(stage) if f.endswith(".so"))
    assert "libnode_launcher.so" in libs, "libnode_launcher.so missing from staging dir"
    with zipfile.ZipFile(out, "w") as zout:
        kept = 0
        for info in zin.infolist():
            fn = info.filename
            if fn.startswith("lib/arm64-v8a/") or fn.startswith("META-INF/"):
                continue
            zout.writestr(fn, zin.read(fn), compress_type=info.compress_type)
            kept += 1
        for f in libs:
            with open(os.path.join(stage, f), "rb") as fh:
                zout.writestr("lib/armeabi-v7a/" + f, fh.read(), compress_type=libmethod)
    print("kept %d entries (dex untouched), added %d armv7 libs -> %s" % (kept, len(libs), out))


if __name__ == "__main__":
    main()
