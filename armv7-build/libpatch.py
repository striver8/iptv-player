"""Redirect the mpv-android armeabi-v7a libplayer.so JNI class lookup from
is.xyz.mpv.MPVLib to dev.jdtech.mpv.MPVLib (the package the app's dex uses).

Usage: python libpatch.py <path/to/libplayer.so>
The original is kept next to it as libplayer.so.orig.
"""
import os
import struct
import sys

DONOR_VA = 0x1861          # "android/graphics/Bitmap$Config" (only used by grabThumbnail, never called by this app)
OLD_NAME_VA = 0x177c       # "is/xyz/mpv/MPVLib"
LITERAL_VA = 0x230c        # literal-pool word (PC-relative offset) feeding the FindClass name load
NEW_NAME = b"dev/jdtech/mpv/MPVLib\x00"


def main() -> None:
    path = sys.argv[1]
    backup = path + ".orig"
    if not os.path.exists(backup):
        with open(path, "rb") as f:
            data = f.read()
        with open(backup, "wb") as f:
            f.write(data)
    with open(backup, "rb") as f:
        d = bytearray(f.read())
    assert bytes(d[DONOR_VA:DONOR_VA + 30]) == b"android/graphics/Bitmap$Config", "unexpected libplayer.so build"
    assert bytes(d[OLD_NAME_VA:OLD_NAME_VA + 17]) == b"is/xyz/mpv/MPVLib", "unexpected libplayer.so build"
    d[DONOR_VA:DONOR_VA + len(NEW_NAME)] = NEW_NAME
    old = struct.unpack_from("<i", d, LITERAL_VA)[0]
    base = OLD_NAME_VA - old            # PC base of the paired "add rX, pc" instruction
    struct.pack_into("<i", d, LITERAL_VA, DONOR_VA - base)
    with open(path, "wb") as f:
        f.write(bytes(d))
    print("patched %s: FindClass name -> %s" % (path, NEW_NAME[:-1].decode()))


if __name__ == "__main__":
    main()
