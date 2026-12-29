# Android 17 QPR2 单主线

## 定稿

- 只做一个 guest 镜像版本：Android 17 QPR2（CP4A.261205.010，SDK 37.2），arm64，纯 AOSP，无 GMS。
- 不再并行做 Android 13 镜像；Android 18 等正式版之后再考虑。
- 当前 App 仓库 `android-native-runtime` 独立建设，不绑 DSH Go，不做插件。

## 当前状态

- App debug APK 云构建已成功（run 52508043675，artifact `android-native-debug-apk`，约 26.9MB）。这是 Wayondroid 基线的可编译 APK，还不是最终的 Android 17 镜像。
- 用户态内核基础：Wayondroid 的 tawcroot + binderd，seccomp/SIGSYS 拦截；需要继续接 Android 17 的启动、HAL 和镜像。

## Android 17 镜像

- 源：AOSP `android-17.0.0_r2` / 分支 `android17-qpr2-release`。
- 目标：`aosp_arm64-trunk_staging-userdebug`（workflow_dispatch 可改目标；需要在云端按 AOSP 17 的 lunch 列表确认最终产品名）。
- 输出：system.img、vendor.img，再打包成 App 可导入的镜像格式。
- 不使用 Google 官方 GSI 作为发布镜像（官方许可不允许再分发）；只在开发时参考。

## 下一阶段

1. 跑 `build-a17-image.yml` 的 AOSP 17 构建，确认真实 lunch 目标和输出镜像。
2. 按输出镜像适配 App 内的启动配置、HAL 垫片和 tawcroot/binderd。
3. 真机验证：启动 Android 17 桌面、触摸、网络、存储、音频、guest root、安装 APK。
4. 最后接 Vulkan/GLES 直通。
