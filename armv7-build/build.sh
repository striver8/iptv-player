#!/bin/bash
# Reproducible armeabi-v7a rebuild of IPTV-Player-1.5.5 (no source code available upstream).
# Requirements: Android build-tools (zipalign, apksigner), a JDK, the NDK only for launcher.c.
set -e
ORIG_APK=IPTV-Player-1.5.5-mobile.apk
STAGE=armv7-libs/armeabi-v7a      # 15 libs, see README section below
BT=/path/to/android-sdk/build-tools/34.0.0
KEYSTORE=my.keystore; KS_PASS=changeit

# 1) stage the 32-bit libraries
#    libnode.so            <- nodejs-mobile v18.20.4 android zip, bin/armeabi-v7a/libnode.so
#    libmpv.so libav*.so libsw*.so libc++_shared.so
#                          <- mpv-android release APK (armeabi-v7a), lib/armeabi-v7a/
#    libijkplayer.so libijkffmpeg.so libijksdl.so
#                          <- ijkplayer-armv7a-0.8.8.aar, jni/armeabi-v7a/
#    libplayer.so          <- from the mpv-android APK, then: python libpatch.py $STAGE/libplayer.so
#    libnode_launcher.so   <- built from launcher.c:
#        $NDK/toolchains/llvm/prebuilt/windows-x86_64/bin/clang --target=armv7a-linux-androideabi26 \
#            --sysroot=$NDK/toolchains/llvm/prebuilt/windows-x86_64/sysroot -O2 -fPIC -shared \
#            launcher.c $STAGE/libnode.so -llog -o $STAGE/libnode_launcher.so
python libpatch.py $STAGE/libplayer.so

# 2) repack (dex files stay byte-identical to the original)
python rebuild_apk.py "$ORIG_APK" "$STAGE" unsigned.apk

# 3) align + sign
"$BT/zipalign" -f 4 unsigned.apk aligned.apk
"$BT/apksigner" sign --ks "$KEYSTORE" --ks-pass "pass:$KS_PASS" --key-pass "pass:$KS_PASS" \
    --out IPTV-Player-1.5.5-armv7.apk aligned.apk
"$BT/apksigner" verify IPTV-Player-1.5.5-armv7.apk
