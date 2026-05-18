from __future__ import annotations

from dschat.client import DeepSeekClient
from dschat.commands import handle_command, HELP_TEXT
from dschat.config import load_config, save_config
from dschat.presets import PRESETS, NEEDS_PRO_MARKER
from dschat.ui import (
    console,
    show_message,
    show_markdown,
    show_help,
    show_stats,
    show_welcome,
    render_streaming,
)


class ChatLoop:
    def __init__(self, client: DeepSeekClient, preset: str = "auto"):
        self.client = client
        self.messages: list[dict] = []
        self._preset_name = preset
        self._pro_armed = False

    # ── preset ──

    @property
    def preset_name(self) -> str:
        return self._preset_name

    @preset_name.setter
    def preset_name(self, name: str) -> None:
        self._preset_name = name
        save_config(preset=name)
        show_message(f"切换到 preset: {name} ({PRESETS[name]['description']})")

    @property
    def preset(self) -> dict:
        return PRESETS[self._preset_name]

    # ── arm / disarm ──

    def arm_pro(self) -> None:
        self._pro_armed = True
        show_message("已武装 — 下回合使用 deepseek-v4-pro", "yellow")

    def disarm_pro(self) -> None:
        self._pro_armed = False
        show_message("已解除武装", "dim")

    # ── 当前回合模型选择 ──

    def _resolve_model(self) -> str:
        if self._pro_armed:
            self._pro_armed = False
            return PRESETS["pro"]["model"]
        return self.preset["model"]

    # ── 消息管理 ──

    def add_system_message(self, content: str) -> None:
        self.messages.insert(0, {"role": "system", "content": content})

    # ── 核心对话步骤 ──

    def step(self, user_text: str) -> str | None:
        """处理用户输入并生成回复。返回回复内容或 None（纯命令）。"""
        action, arg = handle_command(user_text, self._preset_name)

        if action == "arm":
            self.arm_pro()
            return None
        if action == "disarm":
            self.disarm_pro()
            return None
        if action == "preset":
            assert arg is not None
            self.preset_name = arg
            return None
        if action == "info":
            assert arg is not None
            show_message(arg)
            return None
        if action == "help":
            show_help()
            return None
        if action == "stats":
            show_stats(
                self.client.total_prompt_tokens,
                self.client.total_completion_tokens,
            )
            return None
        if action == "clear":
            console.clear()
            show_welcome()
            return None

        # action == "chat" — 正常对话
        return self._chat_step(user_text)

    def _chat_step(self, user_text: str) -> str:
        model = self._resolve_model()
        auto_escalate = self.preset.get("auto_escalate", False)
        pro_armed = self._pro_armed  # 已在下文消费前读取

        self.messages.append({"role": "user", "content": user_text})

        for attempt in range(2):
            current_model = model
            if attempt == 1:
                # 第二回合：升级到 pro
                if not auto_escalate:
                    break
                current_model = PRESETS["pro"]["model"]
                show_message("检测到复杂问题，自动升级到 deepseek-v4-pro", "yellow")

            response = self.client.chat_stream(current_model, self.messages)

            # streaming 渲染
            content = render_streaming(
                response,
                current_model,
                self._preset_name,
                pro_armed,
            )

            # 更新用量（最后一条 chunk 有 usage）
            for chunk in response:
                if chunk.usage:
                    self.client.update_usage(chunk)

            if content:
                self.messages.append({"role": "assistant", "content": content})

            # 检查是否需要自动升级
            if auto_escalate and attempt == 0 and NEEDS_PRO_MARKER in content:
                # 撤回 assistant 消息，重试 pro
                if self.messages and self.messages[-1]["role"] == "assistant":
                    self.messages.pop()
                continue

            return content

        return ""

    # ── REPL ──

    def repl(self) -> None:
        from rich.prompt import Prompt

        show_welcome()

        while True:
            try:
                text = Prompt.ask("\n[bold green]You[/]")
            except (EOFError, KeyboardInterrupt):
                show_message("\n再见！", "dim")
                break

            if not text.strip():
                continue

            if text.strip() == "/exit":
                break

            try:
                self.step(text)
            except Exception as e:
                show_message(f"错误: {e}", "red")
