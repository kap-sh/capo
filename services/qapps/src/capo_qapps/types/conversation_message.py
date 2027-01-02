"""Generated from Smithy shape ``com.amazonaws.qapps#ConversationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qapps.types.sender


class ConversationMessage(TypedDict, closed=True):
    body: "str"
    """<p>The text content of the conversation message.</p>"""
    type: "capo_qapps.types.sender.Sender"
    """<p>The type of the conversation message.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConversationMessage) -> dict:
    out: dict = {}
    out["body"] = value["body"]
    import capo_qapps.types.sender

    out["type"] = capo_qapps.types.sender._serialize_json(value["type"])
    return out
