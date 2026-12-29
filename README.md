# Android Native Runtime

Standalone Android app that runs a native Android guest in an ordinary app, without root or DSH Go.

## Direction

- Userspace Linux kernel semantics (`tawcroot` + `binderd`)
- Native arm64 execution
- Android guest (AOSP / LineageOS, no GMS)
- Vulkan/GLES forwarded to the real device GPU
- Real network, storage, display, input and audio mapped through Android APIs

Based on Wayondroid (GPL-3.0). See `LICENSE` and `README.md` in the upstream project for its status and limitations.

## Cloud build

`.github/workflows/build.yml` builds the debug APK on GitHub Actions and uploads `android-native-debug-apk`.

Milestones: cloud build -> Android 13 guest boot -> display/input/network/storage/audio -> guest root and APK installation -> Android 17 QPR2.
