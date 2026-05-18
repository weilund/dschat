from __future__ import annotations

from typing import Any

from openai import OpenAI


class DeepSeekClient:
    def __init__(self, api_key: str, base_url: str = "https://api.deepseek.com"):
        self.client = OpenAI(api_key=api_key, base_url=base_url)
        self.total_prompt_tokens = 0
        self.total_completion_tokens = 0

    def chat_stream(
        self,
        model: str,
        messages: list[dict],
        tools: list[dict] | None = None,
    ):
        kwargs: dict[str, Any] = {
            "model": model,
            "messages": messages,
            "stream": True,
        }
        if tools:
            kwargs["tools"] = tools

        response = self.client.chat.completions.create(**kwargs)
        return response

    def update_usage(self, response) -> None:
        if response and response.usage:
            self.total_prompt_tokens += response.usage.prompt_tokens or 0
            self.total_completion_tokens += response.usage.completion_tokens or 0

    def usage_summary(self) -> str:
        total = self.total_prompt_tokens + self.total_completion_tokens
        return (
            f"prompt: {self.total_prompt_tokens:,} | "
            f"completion: {self.total_completion_tokens:,} | "
            f"total: {total:,}"
        )
