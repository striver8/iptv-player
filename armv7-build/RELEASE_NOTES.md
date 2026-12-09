Unofficial armeabi-v7a (32-bit) rebuild of IPTV-Player-1.5.5-mobile.apk (versionCode 23, minSdk 26).

**This release replaces the first build (2026-12-01), which did not work: it shipped a dex file Android refuses to load and was missing libnode_launcher.so.**

How this build is made (dex files are byte-identical to the original):
- lib/arm64-v8a replaced by 15 armeabi-v7a libs: nodejs-mobile v18.20.4 armv7 libnode.so, mpv-android armv7 mpv/ffmpeg set, ijkplayer 0.8.8 armv7a trio.
- libnode_launcher.so rebuilt from launcher.c with NDK r27c (armv7a-linux-androideabi26).
- libplayer.so (mpv-android) patched so its JNI class lookup targets dev.jdtech.mpv.MPVLib (libpatch.py).
- Repacked, zipaligned, signed with a self-signed certificate (CN=IPTV armv7 rebuild) - install over the official build requires uninstalling it first.

Tested on BlueStacks 5 (Android 9, x86_64 host with ARM translation, houdini 9.0.7a):
- installs as armeabi-v7a, app starts, UI loads;
- embedded Node.js server (ARM 32-bit libnode.so + rebuilt launcher) boots and serves the channel list (/interface.m3u, 1021 channels at test time);
- ijkplayer ARM 32-bit native engine initializes and fetches streams.
Not verified: video decoding/rendering on real armv7 hardware, and streams whose provider returned HTTP 403 during the test.

SHA-256: see the asset list (file IPTV-Player-1.5.5-armv7.apk).
