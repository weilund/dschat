# dschat

**DeepSeek Flash/Pro Model Switching CLI**

Inspired by Reasonix's dual-gear Flash/Pro mode. Defaults to `deepseek-v4-flash[1m]` for daily use, `/pro` escalates to `deepseek-v4-pro[1m]` for a single turn, then auto-falls back.

## Installation

```bash
pip install dschat
```

Or from source:

```bash
git clone https://github.com/weilund/dschat.git
cd dschat
pip install -e .
```

## Usage

```bash
# Set API key
export DEEPSEEK_API_KEY="sk-xxx"

# Start interactive REPL
dschat

# One-shot query
dschat "Write a quicksort in Python"
```

### Commands

| Command | Action |
|---------|--------|
| `/pro [off]` | Arm/disarm single-turn pro escalation |
| `/preset auto\|flash\|pro` | Switch global preset |
| `/stats` | Show token usage |
| `/clear` | Clear screen |
| `/help` | Show help |
| `/exit` | Exit |

### Presets

| Preset | Model | Description |
|--------|-------|-------------|
| `auto` | flash → auto pro | Auto-escalates on `<<<NEEDS_PRO>>>` |
| `flash` | flash | Locked to flash |
| `pro` | pro | Locked to pro |

## Configuration

`~/.dschat/config.yaml`:

```yaml
api_key: sk-xxx
preset: auto
```

Or via `DEEPSEEK_API_KEY` environment variable.
