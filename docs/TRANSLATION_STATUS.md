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
