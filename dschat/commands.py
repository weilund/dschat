from __future__ import annotations

from dschat.presets import PRESETS


def handle_command(text: str, preset_name: str) -> tuple[str, str | None]:
    """返回 (action, arg)。action 为命令名，None 表示无命令继续对话。"""
    parts = text.strip().split(maxsplit=1)
    if not parts:
        return ("chat", None)

    cmd = parts[0].lower()
    arg = parts[1] if len(parts) > 1 else ""

    if cmd == "/pro":
        if preset_name == "pro":
            return ("info", "已在 pro preset 下，无需武装")
        if arg == "off":
            return ("disarm", None)
        return ("arm", None)

    if cmd == "/preset":
        if arg in PRESETS:
            return ("preset", arg)
        available = ", ".join(PRESETS)
        return ("info", f"可用预设: {available}")

    if cmd == "/help":
        return ("help", None)

    if cmd == "/stats":
        return ("stats", None)

    if cmd == "/clear":
        return ("clear", None)

    return ("chat", None)


HELP_TEXT = """\
[bold]命令:[/bold]
  /pro [off]     下一回合切换到 deepseek-v4-pro，之后自动回退
  /preset <name>  切换全局预设 (auto|flash|pro)
  /stats          显示 token 用量
  /clear          清屏
  /help           显示此帮助

[bold]预设说明:[/bold]
  auto   默认 flash，检测到 "<<<NEEDS_PRO>>>" 自动升级
  flash  锁定 deepseek-v4-flash
  pro    锁定 deepseek-v4-pro
"""
