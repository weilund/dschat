PRESETS = {
    "auto": {
        "model": "deepseek-v4-flash[1m]",
        "auto_escalate": True,
        "description": "默认 flash，检测到 <<<NEEDS_PRO>>> 自动升级",
    },
    "flash": {
        "model": "deepseek-v4-flash[1m]",
        "auto_escalate": False,
        "description": "锁定 flash",
    },
    "pro": {
        "model": "deepseek-v4-pro[1m]",
        "auto_escalate": False,
        "description": "锁定 pro",
    },
}

NEEDS_PRO_MARKER = "<<<NEEDS_PRO>>>"
