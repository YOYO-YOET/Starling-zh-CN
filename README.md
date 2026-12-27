# Starling 简体中文汉化

Starling 是面向 Android 的 Minecraft: Java Edition 客户端。本仓库独立维护 Starling / Sunrise 启动器与游戏内文本的简体中文本地化。

## 上游项目

- Starling：<https://github.com/starling-client/starling>
- Sunrise Launcher：<https://github.com/sunrise-org/sunrise-launcher>

本仓库只保存中文语言资源、校验工具和汉化维护记录，不重新分发上游 APK，也不包含 Minecraft 游戏文件。

## 目录

- `locales/game/zh_cn.json`：游戏内简体中文语言文件。
- `locales/launcher/zh.json`：启动器简体中文语言文件。
- `tools/check_locale.py`：检查 JSON、翻译键覆盖率及格式占位符。
- `docs/TRANSLATION_STATUS.md`：上游版本、当前覆盖情况与维护说明。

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

脚本会报告缺失键、多余键、占位符不一致和 JSON 解析错误。缺失键可能回退到英文，不代表已经完成汉化。

## 许可与声明

Starling、Sunrise Launcher 及其相关代码和资源的版权、商标与许可仍归各自权利人所有。本仓库是非官方社区汉化项目，与 Mojang、Microsoft 或上游开发团队没有隶属关系。使用和再分发上游文件时，请遵守各上游仓库的许可证及附加条款。

汉化文本为独立维护内容；提交前应人工复核术语、语境、格式占位符和界面显示。
