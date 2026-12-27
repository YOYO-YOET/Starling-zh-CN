# Starling 简体中文汉化

**Starling CN** 是面向 Android 玩家制作的 Minecraft Java 版启动器中文移植版。你可以用中文创建游戏实例、调整画面与性能设置、浏览模组和光影，也能管理游戏文件与角色皮肤。新建实例默认使用中文，已有实例保留原先的语言设置。

本项目基于 [Starling](https://github.com/starling-client/starling) 和 [Sunrise](https://github.com/sunrise-org/sunrise)，由社区独立维护，属于非官方版本。安装包不含 Minecraft 游戏文件，沿用上游的登录验证、游戏逻辑和服务协议。

## 重新汉化：Android 启动器中文测试版

本次不使用旧 APK。直接从 v0.9.3 源码修改 Android 启动器，翻译了 728 个硬编码 Rust 文本条目（实际替换 788 处），包含启动首页、视频/性能设置、模组与光影浏览、文件管理、账号及皮肤/披风页面。同时增加 910 字符的 CJK 字体子集与字形回退，解决原 Geist 字体无法显示中文的问题。新 Android 游戏实例默认简体中文，现有实例语言选择仍保留。

安装测试版与原版使用不同应用 ID（`com.yoyo.yoet.starlingzhcn.preview`）和 `StarlingZhCN` 共享目录，避免覆盖原安装数据。Microsoft 登录不会复用上游客户端 ID；测试版需自行注册且获得授权的 ID，或使用上游提供的其他正常账号模式。

[测试构建记录](https://github.com/YOYO-YOET/Starling-zh-CN/actions)：构建成功后可在对应 Run 的 Artifacts 下载新的 ARM64 测试 APK 与 SHA-256 校验值。未构建或未真机验证前不称为正式发行版。

## 汉化范围

本次以 Starling 稳定版 [v0.9.3](https://github.com/starling-client/starling/releases/tag/v0.9.3)（源码提交 `e8f7d1528fd3384287110e52b62f770e0bae0df6`）为基准，对原版已有的游戏译文进行增补和术语校正，独立翻译 Starling Android 专用界面的 334 项文本，并补充 Android 原生字符串资源及部分硬编码提示的本地化。

| 组件 | 中文 / 英文条目 | 说明 |
|---|---:|---|
| Starling 游戏本体 | 578 / 578 | 图形、性能、资源包、模组等 |
| Starling Android 专用 | 334 / 334 | 账号、皮肤、披风、GPU 驱动、触控、性能校准、诊断等 |
| 启动器 Rust 文案 | 728 项 / 788 处 | 直接修改实际 UI，不是桌面启动器语言包 |
| Android 原生资源 | 42 / 42 | 启动、诊断、权限、迁移、构建服务器警告 |
| Sunrise 桌面启动器（历史基准） | 2806 / 2806 | 保留旧版独立资料，不属于 Android APK |

覆盖率仅指上述语言资源和明确纳入的原生提示。其他硬编码字符串以及来自 Minecraft 原版资源的文字未纳入统计。新增和改写内容为 AI 翻译，未标作真人校对；还需 Android 真机检查字体、文本截断与实际语境。

## 源码与使用

此仓库采用**完整汉化源码覆盖层**方式维护：保留英文基准、中文语言文件、可审阅的 Java 定点修改、自动校验脚本和固定上游提交。无须 APK 反编译，也不把上游庞大的源码重复上传。

```bash
git clone https://github.com/YOYO-YOET/Starling-zh-CN.git
git clone --branch v0.9.3 --depth 1 https://github.com/starling-client/starling.git
cd Starling-zh-CN
python3 tools/check_locale.py
python3 tools/apply_locales.py ../starling --check
python3 tools/apply_locales.py ../starling
```

应用后按[上游源码构建说明](https://github.com/starling-client/starling/blob/e8f7d1528fd3384287110e52b62f770e0bae0df6/packaging/android/build_apk.py)自行构建，游戏中选择简体中文；Android 原生提示跟随系统语言。当前仓库通过 Actions 自动进行独立 Android 测试构建，不会自动创建公共 Release。

- `locales/game/`：Sunrise 游戏语言资源。
- `locales/android/`：**Starling Android 真正使用的语言资源**和原生 XML。
- `patches/android-java.json`：针对固定上游版本的可审阅 Java 修改。
- `patches/launcher-rust-zh-cn.json`：启动器 Rust 原文 → 简体中文映射。
- `patches/rust-font-and-defaults.json` 与 `patches/rust-fingerprints.json`：字体、默认语言、测试包标识与源码指纹。
- `fonts/`：用于启动器的 Noto Sans CJK SC 派生字体子集，OFL 1.1。
- `locales/launcher/`：独立的 Sunrise 桌面启动器历史翻译。
- `tools/`：校验与应用脚本。
- [汉化状态及限制](docs/TRANSLATION_STATUS.md)

## 许可与署名

本项目的汉化改动遵循其对应上游源文件的原有许可，不移除作者署名。Starling/Sunrise 的许可为混合许可，包含 PolyForm Shield 1.0.0 与 Sunrise Additional Terms 1.0，历史 Horizon 部分仍为 MIT；不是无条件的 OSI 开源许可。

- [Starling/Sunrise 许可](LICENSE) · [Horizon MIT](licenses/MIT-Horizon.txt) · [第三方声明](licenses/THIRD_PARTY_NOTICES.md)
- [Sunrise 桌面启动器许可](licenses/Sunrise-Launcher-LICENSE)
- [上游分支政策](https://github.com/starling-client/starling/blob/e8f7d1528fd3384287110e52b62f770e0bae0df6/docs/forking.md)

公开发布可安装构建需要遵守上游关于完整源码、免费分发、独立身份、签名及服务的条款；未取得授权不得复用上游专用登录、更新、遥测或签名服务。旧版预览 APK 不包含本次 Android 专用翻译，不能代表本次成果。

Starling、Sunrise、Minecraft 等名称和商标属于各自权利人。本项目与 Mojang、Microsoft 或上述开发团队无隶属关系。
