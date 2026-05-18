from __future__ import annotations

from datetime import datetime
from typing import Iterator

from rich.console import Console, Group
from rich.live import Live
from rich.markdown import Markdown
from rich.panel import Panel
from rich.spinner import Spinner
from rich.table import Table
from rich.text import Text

console = Console()


def make_status_bar(model: str, preset: str, pro_armed: bool) -> Panel:
    model_label = f"[bold cyan]{model}[/]"
    preset_label = f"[yellow]{preset}[/]"
    arm = " [red]⚡ /pro 已武装[/]" if pro_armed else ""
    ts = datetime.now().strftime("%H:%M:%S")
    text = Text.assemble(
        ("Model: ", "bold"),
        (model, "bold cyan"),
        ("  |  Preset: ", "bold"),
        (preset, "yellow"),
        ("  |  ", ""),
        (ts, "dim"),
        arm,
    )
    return Panel(text, style="dim")


def render_streaming(
    generator: Iterator,
    model: str,
    preset: str,
    pro_armed: bool,
) -> str:
    content = ""
    status = make_status_bar(model, preset, pro_armed)
    spinner = Spinner("dots")

    with Live(Group(spinner, status), console=console, refresh_per_second=12) as live:
        for chunk in generator:
            delta = chunk.choices[0].delta if chunk.choices else None
            if delta and delta.content:
                content += delta.content
                md = Markdown(content)
                live.update(Group(md, status))

    return content


def show_message(text: str, style: str = "green") -> None:
    console.print(Text(text, style=style))


def show_markdown(text: str) -> None:
    console.print(Markdown(text))


def show_help() -> None:
    from dschat.commands import HELP_TEXT

    console.print(Markdown(HELP_TEXT))


def show_stats(prompt_tokens: int, completion_tokens: int) -> None:
    total = prompt_tokens + completion_tokens
    table = Table(title="Token 用量")
    table.add_column("类型", style="cyan")
    table.add_column("数量", justify="right")
    table.add_row("Prompt tokens", f"{prompt_tokens:,}")
    table.add_row("Completion tokens", f"{completion_tokens:,}")
    table.add_row("总计", f"{total:,}", style="bold")
    console.print(table)


def show_welcome() -> None:
    from dschat import __version__

    text = Text.assemble(
        ("dschat ", "bold cyan"),
        (f"v{__version__}", "dim"),
        (" — DeepSeek Flash/Pro CLI", "white"),
    )
    console.print(Panel(text, style="green"))
    show_help()
