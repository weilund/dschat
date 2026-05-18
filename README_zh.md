# dschat

**DeepSeek Flash/Pro 模型切换 CLI**

灵感来自 Reasonix 的 Flash/Pro 双档位模式。日常用 `deepseek-v4-flash[1m]`，复杂问题 `/pro` 单回合切到 `deepseek-v4-pro[1m]`，下回合自动回退。

## 安装

```bash
pip install dschat
```

或者从源码安装：

```bash
git clone https://github.com/weilund/dschat.git
cd dschat
pip install -e .
```

## 使用

```bash
# 设置 API Key
export DEEPSEEK_API_KEY="sk-xxx"

# 启动交互式对话
dschat

# 单次对话
dschat "用 Python 写一个快速排序"
```

### 命令

| 命令 | 行为 |
|------|------|
| `/pro [off]` | 武装/解除下一回合升档到 pro |
| `/preset auto\|flash\|pro` | 切换全局预设 |
| `/stats` | 显示 token 用量 |
| `/clear` | 清屏 |
| `/help` | 显示帮助 |
| `/exit` | 退出 |

### 预设

| 预设 | 模型 | 说明 |
|------|------|------|
| `auto` | flash → 可自动升级 pro | 检测到 `<<<NEEDS_PRO>>>` 自动升级 |
| `flash` | flash | 锁定 flash，永不升级 |
| `pro` | pro | 锁定 pro |

## 配置

配置文件 `~/.dschat/config.yaml`：

```yaml
api_key: sk-xxx
preset: auto
```

也可通过环境变量 `DEEPSEEK_API_KEY` 设置。

## Skill 复用

本仓库包含 [Claude Code](https://claude.ai/claude-code) Skill 定义文件（`skill/SKILL.md`），可直接作为 Claude Code skill 加载，让 Claude 自动使用 Flash/Pro 双档位模式。
