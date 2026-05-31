# 🇨🇳 Hermes Agent 中文汉化包

> 将 [Hermes Agent](https://github.com/NousResearch/hermes-agent) 的全部用户可见界面翻译为中文

**适用版本:** Hermes Agent v0.15.1  
**维护者:** fbc299  
**最后更新:** 2026-05-31

---

## 📖 汉化范围

### 三个核心文件

| 文件 | 汉化内容 | 翻译数量 |
|------|---------|---------|
| `hermes_cli/commands.py` | CLI 命令描述、@-reference 自动补全、帮助文本 | ~84 处 |
| `gateway/run.py` | 网关消息、限流提示、平台消息、Discord/Telegram/Discord 专用消息、生命周期日志 | ~128 处 |
| `run_agent.py` | 代理错误消息、模型兼容提示、配置错误、日志 | ~17 处 |

**总计约 229 处翻译。**

### 翻译分类

#### 🔴 用户直接可见（优先级最高）
- CLI 命令 `--help` 帮助文本（`hermes run --help`、`hermes cron --help` 等）
- `/queue`、`/steer`、`/subgoal` 等斜杠命令的用法提示
- `approve`/`deny` 确认对话框提示词
- 路由降级、代理模式切换提示
- 模型配置错误提示（缺少 API key、base_url 未配置等）
- 配额用尽提示（请求限制、上下文窗口超限）
- 认证失败、连接超时等错误消息
- @-reference 自动补全描述（`@plan`、`@workspace`、`@approval` 等）

#### 🟡 平台特定消息
- **Telegram:** 话题模式切换、会话查找失败、话题已满等
- **Discord:** 语音频道连接/断开、语音权限不足等
- **飞书/微信:** 通用平台适配消息

#### 🟢 日志与调试信息
- 网关生命周期日志（启动/停止/重启/崩溃恢复）
- 缓存清理、锁定释放、频道目录刷新
- 代理错误上下文注入日志
- Copilot ACP 降级警告

---

## 🚀 快速安装

### 方法一：自动安装脚本（推荐）

```bash
# 克隆仓库
git clone https://github.com/fbc299/hermes-zh.git
cd hermes-zh

# 运行安装脚本
bash install.sh
```

脚本会自动：
1. 检测你的 Hermes venv 路径
2. 备份原始文件（`.bak.YYYYMMDDHHMMSS` 格式）
3. 覆盖 `venv` 和 `~/.local` 两处路径
4. 执行语法检查

### 方法二：手动安装

```bash
# 找到你的 site-packages 路径
SITE=$(python3 -c "import hermes_cli; import os; print(os.path.dirname(os.path.dirname(hermes_cli.__file__)))")

# 备份
cp "$SITE/hermes_cli/commands.py" "$SITE/hermes_cli/commands.py.bak"
cp "$SITE/gateway/run.py" "$SITE/gateway/run.py.bak"
cp "$SITE/run_agent.py" "$SITE/run_agent.py.bak"

# 覆盖
cp files/commands.py "$SITE/hermes_cli/commands.py"
cp files/run.py "$SITE/gateway/run.py"
cp files/run_agent.py "$SITE/run_agent.py"
```

### 安装选项

```bash
# 仅汉化 venv 路径
bash install.sh --venv-only

# 仅汉化 ~/.local 路径
bash install.sh --local-only

# 指定 venv 路径
bash install.sh --venv /path/to/your/venv
```

---

## ⚠️ 重要说明

### 为什么需要覆盖两处路径？

Hermes Agent 的 Python 包可能存在于两个位置：

1. **venv 路径** — 如 `/vol1/fbc299/hermes-venv/lib/python3.11/site-packages/`
2. **~/.local 路径** — `/home/<user>/.local/lib/python3.11/site-packages/`

Python 的模块加载优先级是 `~/.local` > `venv`。如果只汉化了 venv 路径，但 `~/.local` 有原版文件，Python 会优先加载 `~/.local` 的英文版。

**建议：两处都覆盖，确保万无一失。**

### hermes update 后需重新汉化

运行 `hermes update` 会覆盖已汉化的文件。更新后需重新执行：

```bash
cd hermes-zh && bash install.sh
```

### 不影响核心功能

汉化仅修改字符串常量，不改变任何逻辑、API 调用或数据流。所有翻译保持原始语义，技术术语（如 API key、base_url、token 等）保留英文。

---

## 📋 翻译对照表（部分示例）

| 原文 | 译文 |
|------|------|
| `No config found` | `未找到配置` |
| `Edit file {name}` | `编辑文件 {name}` |
| `Voice channel connected` | `已连接语音频道` |
| `Rate-limited by model provider` | `模型提供方限流` |
| `Missing API key for provider` | `未配置 API key` |
| `Unknown error` | `未知错误` |
| `Model is not vision-capable` | `模型不支持视觉` |
| `approve ✅ / deny ❌` | `approve 确认运行 ✅ / deny 跳过 ❌` |
| `Command returned no output.` | `命令无输出。` |
| `Quick command timed out` | `快速命令超时` |
| `Session not found` | `未找到会话` |

---

## 🔧 恢复原版

```bash
# 找到备份文件
SITE=$(python3 -c "import hermes_cli; import os; print(os.path.dirname(os.path.dirname(hermes_cli.__file__)))")
ls "$SITE/hermes_cli/commands.py.bak"*

# 恢复（替换时间戳为实际值）
cp "$SITE/hermes_cli/commands.py.bak.20260531205700" "$SITE/hermes_cli/commands.py"
cp "$SITE/gateway/run.py.bak.20260531205700" "$SITE/gateway/run.py"
cp "$SITE/run_agent.py.bak.20260531205700" "$SITE/run_agent.py"
```

---

## 📊 技术细节

- **翻译工具:** Hermes Agent 自身（AI 辅助翻译 + 人工校对）
- **翻译策略:** 逐文件扫描 → 提取英文字符串 → 分类（用户可见/日志/技术）→ 翻译 → 语法检查 → 同步
- **质量保证:** 每次翻译后执行 `py_compile` 语法检查，确保无语法错误
- **路径同步:** venv 和 ~/.local 两处路径通过 MD5 校验保持一致

---

## 🤝 贡献

发现遗漏的英文字符串？欢迎提 Issue 或 PR！

```bash
# 搜索遗漏的英文
grep -n '"[A-Z][a-z].*"' files/run.py | grep -v '#\|import\|http\|def \|class '
```

---

## 📄 许可

MIT License - 与 Hermes Agent 保持一致。
