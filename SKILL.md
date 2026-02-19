---
name: netease-mc-dev
description: "网易我的世界（中国版）开发助手。涵盖 ModAPI（接口、事件、枚举值）、Apollo 联机服务器 SDK、PresetAPI 预设架构、开发指南（mcguide）、联机开发指南（mconline）。适用于编写 Python Mod 脚本、查询 API 接口、处理事件监听、使用枚举常量、开发 Apollo 网络服插件、自定义游戏内容等场景。"
metadata:
  author: NetEase MC Docs
  version: "3.7"
  language: zh-CN
---

# 网易我的世界开发助手

## 概述

本 skill 提供网易《我的世界》中国版开发者技术手册的完整参考，包括五大模块：

1. **ApiDocs/1-ModAPI** — Mod 开发基石，用于自定义修改游戏内容（接口、事件、枚举值）
2. **ApiDocs/2-Apollo** — 网络游戏服务器集群开发部署工具（SDK、官方插件、第三方插件）
3. **ApiDocs/3-PresetAPI** — 预设架构专用 API（预设对象、零件、预设管理）
4. **mcguide** — 开发指南教程（Mod 开发入门、自定义内容、界面交互、预设编程等）
5. **mconline** — 联机开发指南（addon 教程、联机大厅、服务器开发等）

## 使用场景

当用户需要以下帮助时触发本 skill：

- 编写网易 MC Python Mod 脚本
- 查询 ModAPI 接口的参数、返回值、使用示例
- 监听或处理游戏事件（方块、实体、玩家、物品、UI 等）
- 使用枚举常量（EntityType、EffectType、ItemCategory 等）
- 开发 Apollo 网络服插件（控制服、功能服、大厅与游戏服）
- 使用 PresetAPI 进行预设架构开发
- 自定义游戏内容（物品、方块、实体、UI、特效等）
- 联机大厅和服务器开发

## 参考文档结构（按需加载）

### ModAPI 接口

核心 API 按模块分类，每个文件包含接口列表、参数说明、返回值和示例代码：

- 世界: `ApiDocs/1-ModAPI/接口/世界/索引.md`（地图、天气、实体管理、指令、方块管理、时间、消息、渲染、游戏规则等）
- 实体: `ApiDocs/1-ModAPI/接口/实体/索引.md`（属性、行为、渲染、背包、状态效果、自定义属性等）
- 玩家: `ApiDocs/1-ModAPI/接口/玩家/索引.md`（属性、行为、背包、摄像机、权限、渲染、导航等）
- 方块: `ApiDocs/1-ModAPI/接口/方块/索引.md`（属性、容器、方块实体、红石、渲染、方块状态等）
- 物品: `ApiDocs/1-ModAPI/接口/物品.md`
- 特效: `ApiDocs/1-ModAPI/接口/特效/索引.md`（粒子、序列帧、微软粒子、文字面板、模型特效）
- 控制: `ApiDocs/1-ModAPI/接口/控制.md`
- 模型: `ApiDocs/1-ModAPI/接口/模型.md`
- 渲染: `ApiDocs/1-ModAPI/接口/渲染.md`
- 物理: `ApiDocs/1-ModAPI/接口/物理.md`
- 音效: `ApiDocs/1-ModAPI/接口/音效.md`
- 通用: `ApiDocs/1-ModAPI/接口/通用/索引.md`（事件、工具、数学、本地存储、Component、System）
- 自定义UI: `ApiDocs/1-ModAPI/接口/自定义UI/索引.md`（UI控件、UI界面、自定义书本、自定义成就系统）
- 虚拟世界: `ApiDocs/1-ModAPI/接口/虚拟世界/索引.md`
- 后处理: `ApiDocs/1-ModAPI/接口/后处理/索引.md`
- 原生UI: `ApiDocs/1-ModAPI/接口/原生UI.md`
- 商城/成就/联机大厅/游戏设置: `ApiDocs/1-ModAPI/接口/` 下对应文件
- API 完整索引: `ApiDocs/1-ModAPI/接口/Api索引表.md`

### ModAPI 事件

- 事件总索引: `ApiDocs/1-ModAPI/事件/事件索引表.md`
- 按模块: 世界、实体、玩家、方块、物品、控制、UI、模型、物理、音效、游戏设置、联机大厅

### ModAPI 枚举值

- 枚举索引: `ApiDocs/1-ModAPI/枚举值/索引.md`
- 各枚举定义: `ApiDocs/1-ModAPI/枚举值/<EnumName>.md`（共73个）

### Apollo SDK

- SDK 接口: `ApiDocs/2-Apollo/4-SDK/` 下各文件（控制服/功能服/大厅与游戏服 的事件和API、公共API、服务器通信、运营指令）
- 插件简介: `ApiDocs/2-Apollo/5-官方插件简介.md`、`ApiDocs/2-Apollo/6-第三方插件简介.md`

### PresetAPI

- 预设管理: `ApiDocs/3-PresetAPI/预设管理/PresetApi.md`
- 通用对象: `ApiDocs/3-PresetAPI/预设对象/通用/`
- 零件: `ApiDocs/3-PresetAPI/预设对象/零件/`
- 预设: `ApiDocs/3-PresetAPI/预设对象/预设/`

### 开发指南 (mcguide)

Mod 开发教程和指南，包含：
- Mod 开发入门与基础概念: `mcguide/20-玩法开发/`
- 自定义游戏内容（物品、方块、实体、UI）: `mcguide/20-玩法开发/15-自定义游戏内容/`
- 模组SDK编程: `mcguide/20-玩法开发/13-模组SDK编程/`
- 预设玩法编程: `mcguide/20-玩法开发/14-预设玩法编程/`
- 界面与交互: `mcguide/18-界面与交互/`
- 开发工作台: `mcguide/10-新内容/1-开发工作台/`

### 联机开发指南 (mconline)

联机和 addon 开发教程：
- addon 教程: `mconline/10-addon教程/`
- 联机相关开发: `mconline/` 下各章节

## 工作流程

### 1) 确定用户需求

- 查 API 接口/事件/枚举 → 查 `ApiDocs/`
- 学习开发方法/教程 → 查 `mcguide/` 或 `mconline/`
- 网络服开发 → 查 `ApiDocs/2-Apollo/`
- 预设架构 → 查 `ApiDocs/3-PresetAPI/`

### 2) 查阅对应文档

- 先查阅对应模块的**索引文件**了解可用接口列表
- 再查阅具体接口文件获取参数、返回值和示例代码
- 如需查枚举常量，查阅 `ApiDocs/1-ModAPI/枚举值/`

### 3) 编写代码

- Mod 使用 Python 编写
- 服务端: `import mod.server.extraServerApi as serverApi`
- 客户端: `import mod.client.extraClientApi as clientApi`
- 组件工厂: `serverApi.GetEngineCompFactory()` / `clientApi.GetEngineCompFactory()`
- 创建组件: `factory.CreateXxx(entityId)`
- 事件监听: `self.ListenForEvent(namespace, systemName, eventName, self, callback)`
- 事件触发: `self.CreateEventData()` + `BroadcastEvent`

### 4) 回答问题

- 引用具体的 API 名称、参数、返回值
- 提供可运行的示例代码
- 说明接口属于服务端还是客户端
- 注明 API 版本要求（如有）

## 输出规范

- 使用中文回答
- API 名称保持英文原名
- 代码示例使用 Python
- 明确标注服务端/客户端
- 引用参数表格时保留原始表格格式
