"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#MessageBasedTriggerInput``."""

from typing_extensions import TypedDict


class MessageBasedTriggerInput(TypedDict, closed=True):
    message_count: "int"
    """<p>The number of messages that trigger memory processing.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MessageBasedTriggerInput) -> dict:
    out: dict = {}
    out["messageCount"] = value.get("message_count", 6)
    return out
