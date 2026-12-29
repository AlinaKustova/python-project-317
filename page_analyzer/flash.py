from typing import Literal

from fastapi import Request


def add_flash(
    request: Request,
    text: str,
    category: Literal["success", "error", "info"] = "info",
) -> None:
    messages = list(request.session.get("flash_messages", []))
    messages.append({"category": category, "text": text})
    request.session["flash_messages"] = messages


def pop_flash_messages(request: Request) -> list[dict[str, str]]:
    messages: list[dict[str, str]] = request.session.pop("flash_messages", [])
    return messages