# 汉化状态

## 固定基准

Starling v0.9.3 · `e8f7d1528fd3384287110e52b62f770e0bae0df6`，上游路径：

| 仓库内资源 | 上游位置 |
|---|---|
| `locales/game/{en_us,zh_cn}.json` | `crates/sunrise-client/assets/sunrise/lang/` |
| `locales/android/{en_us,zh_cn}.json` | `crates/starling-platform/assets/lang/` |
| `locales/android/res/` | `packaging/android/res/` |
| `patches/android-java.json` | `packaging/android/java/io/github/juanluci/starling/` |

游戏英文基准从旧版 575 项更新到 578 项，新增 3 项译文，同时修正 43 项已有文案（包括漏译、GPU/光影及游戏性能术语）。此前缺失的 Starling Android 平台文件包含 334 项英文；该版本上游中文文件只有 1 项，本次独立翻译全部 334 项。Android 原生资源新增 21 项，并翻译已有 21 项，通过 4 个 Java 源文件内的 22 处精确替换让相关提示使用 Android 字符串资源。

桌面启动器 2806 项是历史独立项目（sunrise-org/sunrise-launcher）的翻译快照，保留作为参考，不应用到 Android 源码。

## 校验与限制

- 本地运行 `python3 tools/check_locale.py`，检查各语言文件 JSON 结构、重复键、缺失/多余键、空译文、占位符一致性。
- `python3 tools/apply_locales.py ../starling --check` 检查上游英文基准、Android XML 资源及 Java 精确匹配；不写入上游。
- 已基于 v0.9.3 实际获取的相关源文件进行本地补丁应用及重复应用测试。
- 新译文尚未由真人逐项审校，未标记为真人审校。完整 APK 编译、安装及真机截图测试仍待验证。
- 不承诺所有硬编码文本均已纳入资源，也不替换用户合法取得的 Minecraft 本体语言资源。
- 上游不使用单一 MIT 许可。此仓库保留对应授权文本；暂不自动分发新安装包。历史 APK 并不包含这一批改动。

## 继续维护

上游更新后，先更新英文基准并审查差异，再更新中文。脚本对不同版本或 Java 不匹配会拒绝应用，避免静默破坏源码。需要构建 APK 时使用自己的独立应用标识、签名及依法授权的服务；完整源代码应与公开发行的构建同步提供。

## 第二次修订：Android Launcher 硬编码翻译

- 直接从 v0.9.3 的 `ha_launcher` 十个 Rust 文件提取并独立翻译 728 个固定文案，实际匹配 788 处，保留格式化参数和操作 ID。
- 新增字形选择与缓存键区分，在真实 UI 测量、裁切与绘制路径中使用同一个中文回退字体；自带 910 个非 ASCII 字符的简体中文子集（另含基础 ASCII），其他 CJK 字形尝试系统字体。字体来源及许可见 `fonts/OFL.txt`。
- 新 Android 实例默认 `zh_cn`，仍可通过游戏设置更改；各源码文件补丁前后有 SHA-256 指纹。
- 独立测试包名和共享数据目录，不复用官方 Microsoft 客户端 ID。
- 已基于实际取得的上游文件完成 25 个文件的合并补丁预检、应用及重复应用测试；字体字符映射已核验。GitHub Actions 测试编译及真机画面待验证。
