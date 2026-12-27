# Starling 简体中文汉化

Starling 是面向 Android 的 Minecraft: Java Edition 客户端。本仓库独立维护 Starling / Sunrise 启动器与游戏内文本的简体中文本地化。

## 上游项目

- Starling：<https://github.com/starling-client/starling>
- Sunrise Launcher：<https://github.com/sunrise-org/sunrise-launcher>

本仓库保存中文语言资源、英文基准文件、校验工具和汉化维护记录，不重新分发上游 APK，也不包含 Minecraft 游戏文件。

## 当前状态

- 游戏本体：575 / 575 个语言键，缺失 0。
- 启动器：2806 / 2806 个语言键，缺失 0。
- JSON 结构检查：通过。
- 格式占位符检查：通过，未发现不匹配。

完整覆盖不等于所有译文都已由人工审校。新补齐的内容经过机器辅助翻译，仍建议熟悉游戏术语的中文使用者进行实际界面复核。

## 目录

- `locales/game/zh_cn.json`：游戏内简体中文语言文件。
- `locales/game/en_us.json`：对应英文基准。
- `locales/launcher/zh.json`：启动器简体中文语言文件。
- `locales/launcher/en.json`：对应英文基准。
- `tools/check_locale.py`：检查 JSON、翻译键覆盖率及格式占位符。
- `docs/TRANSLATION_STATUS.md`：上游版本、覆盖情况与维护说明。

## 使用

将对应 JSON 文件放回上游项目的原语言文件位置：

- 游戏：`crates/sunrise-client/assets/sunrise/lang/zh_cn.json`
- 启动器：`lang/zh.json`

请先备份原文件。若上游更新了语言键，应先合并新键，再运行校验脚本。

## 校验

需要 Python 3：

```bash
python3 tools/check_locale.py
```

脚本会报告缺失键、多余键、占位符不一致和 JSON 解析错误。提交前还应检查界面显示、术语一致性、按钮长度和上下文。

## 许可与声明

Starling、Sunrise Launcher 及其相关代码和资源的版权、商标与许可仍归各自权利人所有。本仓库是非官方社区汉化项目，与 Mojang、Microsoft 或上游开发团队没有隶属关系。使用和再分发上游文件时，请遵守各上游仓库的许可证及附加条款。

汉化文本为独立维护内容。机器辅助生成的译文应经过人工校对后再标记为已审校。
