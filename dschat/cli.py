from __future__ import annotations

import os
import sys

from dschat.client import DeepSeekClient
from dschat.config import load_config
from dschat.loop import ChatLoop
from dschat.ui import show_message


def main() -> None:
    config = load_config()
    api_key = config["api_key"] or os.environ.get("DEEPSEEK_API_KEY")

    if not api_key:
        show_message(
            "错误: 请设置 DEEPSEEK_API_KEY 环境变量或在 ~/.dschat/config.yaml 中配置",
            "red",
        )
        sys.exit(1)

    preset = config["preset"]
    client = DeepSeekClient(api_key)
    loop = ChatLoop(client, preset)

    # 解析命令行参数作为单次对话
    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
        result = loop.step(text)
        if result:
            print(result)
        return

    loop.repl()


if __name__ == "__main__":
    main()
