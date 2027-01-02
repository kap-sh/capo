"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#MessageBasedTrigger``."""

from typing_extensions import NotRequired, TypedDict


class MessageBasedTrigger(TypedDict, closed=True):
    message_count: NotRequired["int"]
    """<p>The number of messages that trigger memory processing.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MessageBasedTrigger:
    out: MessageBasedTrigger = {}  # type: ignore[typeddict-item]
    if data.get("messageCount") is not None:
        out["message_count"] = data["messageCount"]
    return out
