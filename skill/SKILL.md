---
name: dschat
description: DeepSeek Flash/Pro 双档位模型切换。默认 flash 快速响应，/pro 单回合升档到 pro 处理复杂问题后自动回退。包含 auto（自动检测升级）、flash（锁定）、pro（锁定）三种预设。
model: deepseek-v4-flash[1m]
---

# dschat — DeepSeek Flash/Pro 模型切换 CLI

## 行为

作为 dschat skill 加载后，Claude 将使用 DeepSeek 的 Flash/Pro 双档位模式工作：

1. **默认使用 `deepseek-v4-flash[1m]`** — 快速响应日常问题
2. **遇到复杂问题调用 `/pro`** — 单回合切换到 `deepseek-v4-pro[1m]`
3. **`/pro` 后自动回退** — 升档仅生效一回合，之后回到 flash
4. **`auto` 预设** — 检测到 `<<<NEEDS_PRO>>>` 标记时自动升级

## 可用命令

在对话中使用的命令：

| 命令 | 行为 |
|------|------|
| `/pro [off]` | 下一回合切换到 pro 处理，之后回退 flash |
| `/preset auto\|flash\|pro` | 切换全局默认档位 |
| `/stats` | 显示当前会话 token 用量 |
| `/clear` | 清屏 |
| `/help` | 显示帮助信息 |

## 调用方式

### 方式一：作为 CLI 独立运行

```bash
pip install dschat
export DEEPSEEK_API_KEY="sk-xxx"
dschat
```

### 方式二：作为 Claude Code Skill 加载

在 `~/.claude/settings.json` 中配置：

```json
{
  "skills": {
    "dschat": {
      "path": "path/to/dschat/skill/SKILL.md"
    }
  }
}
```

然后在 Claude Code 中使用 `/dschat` 激活双档位模式。

### 方式三：作为 Python 包导入

```python
from dschat.loop import ChatLoop
from dschat.client import DeepSeekClient

client = DeepSeekClient("sk-xxx")
loop = ChatLoop(client, preset="auto")
loop.step("你的问题")
```

## 配置

- API Key: 环境变量 `DEEPSEEK_API_KEY` 或 `~/.dschat/config.yaml`
- 默认预设: `auto`（支持自动检测升级）
- API 端点: `https://api.deepseek.com`
