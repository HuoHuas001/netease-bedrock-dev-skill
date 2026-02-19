# 网易我的世界开发助手 Skill

适用于 Claude Code 的网易《我的世界》中国版 Mod 开发 Skill。

提供官方开发者文档的完整 API 参考、开发指南和联机教程。

## 安装

### 方式一：克隆仓库

```bash
cd ~/.claude/skills
git clone https://github.com/YOUR_USERNAME/netease-mc-dev.git
```

### 方式二：符号链接（本地开发）

```bash
# Windows
mklink /D C:\Users\<用户名>\.claude\skills\netease-mc-dev <本仓库路径>

# Linux/macOS
ln -s /本仓库路径 ~/.claude/skills/netease-mc-dev
```

## 目录结构

| 目录 | 文件数 | 说明 |
|------|--------|------|
| `ApiDocs/1-ModAPI/` | 265 | ModAPI 参考文档（接口、事件、枚举值、更新信息） |
| `ApiDocs/2-Apollo/` | - | Apollo 服务器 SDK（大厅、游戏服、控制服 API） |
| `ApiDocs/3-PresetAPI/` | - | 预设架构 API（游戏对象、零件、预设） |
| `mcguide/` | 559 | 开发指南与教程 |
| `mconline/` | 641 | 联机开发指南与 addon 教程 |

**共计 1465 篇 Markdown 文档**

## 涵盖内容

- **ModAPI** — Mod 核心开发：世界、实体、玩家、方块、物品、UI、特效、物理、音效、渲染等
- **Apollo SDK** — 联机服务器集群开发：控制服、功能服、大厅与游戏服 API、服务器通信
- **PresetAPI** — 预设架构：游戏对象、坐标变换、零件、实体/玩家/特效/方块预设
- **开发指南** — Mod 开发入门教程、自定义内容、界面交互、预设编程
- **联机指南** — Addon 教程、联机大厅开发

## 使用方法

安装后，当你向 Claude Code 询问网易 MC 开发相关问题时，Skill 会自动激活：

- "怎么监听网易 MC 的玩家事件？"
- "设置方块属性的 API 是什么？"
- "帮我写一个追踪玩家背包变化的 Mod"
- "怎么创建自定义 UI 面板？"

## 数据来源

所有文档抓取自网易我的世界官方开发者网站（`mc.163.com`）。可使用 `scraper.py` 重新抓取 API 文档，使用 `cleanup.py` 清理 Markdown 输出。

## 许可

文档内容版权归网易所有。本仓库仅供个人开发辅助使用。
