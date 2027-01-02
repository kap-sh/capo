"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#Message``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string


class Message(TypedDict, closed=True):
    message_text: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The text of a readiness check message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Message:
    out: Message = {}  # type: ignore[typeddict-item]
    if data.get("messageText") is not None:
        out["message_text"] = data["messageText"]
    return out
