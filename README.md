# 🇨🇳 Hermes Agent 中文汉化包

> 将 [Hermes Agent](https://github.com/NousResearch/hermes-agent) 的全部用户可见界面翻译为中文

一个完整的、基于官方 i18n 框架的中文汉化项目。覆盖 Hermes 的所有静态界面消息和启动随机提示，让中文用户告别满屏英文。

<div align="center">

![版本](https://img.shields.io/badge/适用版本-v0.20.0-2ea44f)
![维护](https://img.shields.io/badge/维护者-fbc299-blue)
![状态](https://img.shields.io/badge/状态-完整可用-brightgreen)

</div>

---

## 📦 项目结构

```
hermes-zh/
├── README.md              # 本说明文档
├── locales/
│   └── zh.yaml            # ★ 主翻译文件（442 行完整中文翻译）
└── hermes_cli/
    └── tips.py            # ★ 启动随机提示（380 条中文 + 英文双语语料）
```

---

## 🎯 汉化内容详解

### 1. `locales/zh.yaml` — 静态消息目录

这是 Hermes 官方 i18n 框架（`agent/i18n.py`）的核心语言文件，与 `en.yaml` 键完全一一对应、无遗漏。覆盖：

| 分类 | 内容 | 键前缀 |
|------|------|--------|
| **命令批准** | 危险命令确认、超时、拒绝、允许 | `approval.*` |
| **会话重置** | "✨ 会话已重置！重新开始。"、"✦ 提示：" | `gateway.reset.*` |
| **模型切换** | 切换确认、上下文/费用/能力显示 | `gateway.model.*` |
| **压缩** | 上下文压缩、失败、中止提示 | `gateway.compress.*` |
| **撤销/回滚** | undo、rollback、checkpoint | `gateway.undo.*`、`gateway.rollback.*` |
| **语音模式** | 语音开关、TTS 说明、Discord 频道 | `gateway.voice.*` |
| **推理设置** | `/reasoning` 各种反馈 | `gateway.reasoning.*` |
| **用量统计** | 令牌使用、费用、上下文明细 | `gateway.usage.*` |
| **人格/技能/看板** | personality、reload_skills、kanban | 对应键 |
| **状态/上下文** | `/context`、`/status` 界面 | `gateway.context.*`、`gateway.status.*` |

### 2. `hermes_cli/tips.py` — 启动随机提示

新增 `TIPS_ZH`（380 条中文提示），与原有英文 `TIPS` 一一对应。`get_random_tip()` 通过 `agent.i18n.get_language()` 读取语言设置自动切换：

- 语言为 `zh` → 显示中文提示
- 语言为其他 → 显示英文提示（不影响非中文用户）

改进的 `get_random_tip()`：

```python
def get_random_tip(exclude_recent: int = 0) -> str:
    lang = get_language()
    corpus = TIPS_ZH if lang == "zh" else TIPS
    return random.choice(corpus)
```

---

## 🔧 安装方法

> ⚠️ **前提：** 汉化基于源码编辑方式，需要你有 Hermes 的源码目录（pip 安装方式不可用，需 git clone 源码）。

### 方式一：直接替换源码文件（推荐）

```bash
# 1. 复制翻译文件
cp locales/zh.yaml /path/to/hermes-agent-src/locales/zh.yaml
cp hermes_cli/tips.py /path/to/hermes-agent-src/hermes_cli/tips.py

# 2. 设置中文界面
hermes config set display.language zh

# 3. 重启 Hermes 生效
hermes gateway restart
```

**前置要求：** `tips.py` 顶部需要 `from agent.i18n import get_language`（本仓库已包含），`zh.yaml` 需要 Hermes 源码的 `locales/` 目录存在。

### 方式二：完整源码对比

如果只想看改动，可对比官方 `hermes_cli/tips.py` 与本仓库版本，差异即为中文化逻辑。

---

## ✨ 汉化效果示例

**安装前（英文）：**

```
✨ Session reset! Starting fresh.
✦ Tip: An empty cron script stdout means silent tick — nothing is delivered, perfect for threshold watchdogs.
⚠️  DANGEROUS COMMAND: rm -rf /
   [o]Once  |  [s]Session  |  [a]Always  |  [d]Deny
```

**安装后（中文）：**

```
✨ 会话已重置！重新开始。
✦ 提示：Cron 脚本 stdout 为空意味着静默执行 — 不投递任何内容，非常适合阈值看门狗。
⚠️  危险命令： rm -rf /
   [o]仅此一次  |  [s]本次会话  |  [a]永久允许  |  [d]拒绝
```

---

## 📌 哪些没翻译（官方设计如此）

以下内容按 Hermes 官方 `en.yaml` 头部的范围说明**刻意保持英文**，本汉化不越界：

| 内容 | 原因 |
|------|------|
| Agent 生成的对话正文 | 由 LLM 产出，非界面硬编码 |
| 日志行、错误堆栈 | 调试信息，翻译无意义 |
| 工具输出 | 命令执行结果，保持原样 |
| 斜杠命令描述（`/help` 简介） | 官方 i18n 框架不翻译此类内容 |

---

## ✅ 版本兼容

- **当前适用：** Hermes Agent v0.20.0（2026.8 Herald Release）
- **语言框架：** `agent/i18n.py`（`t()` + `get_language()` + `_load_catalog()`）
- **注意：** 升级 Hermes 后需重新同步 `zh.yaml` 与上游 `en.yaml` 的键（本汉化已确保键完全一致）

---

## 📄 更新日志

- **2026-08-16** — 项目重建：清除旧版 v0.15.1 汉化包（旧结构为 commands.py/run.py/run_agent.py 三个大文件），重建为基于官方 i18n 框架的新结构。新增 `tips.py` 380 条中文提示，`zh.yaml` 完整翻译
- **2026-05-31** — 初始发布（旧版，已废弃）

---

## 👤 维护

**作者：** fbc299  
**项目主页：** <https://github.com/fbc299/hermes-zh>

如果觉得有用，点个 ⭐ 支持一下！