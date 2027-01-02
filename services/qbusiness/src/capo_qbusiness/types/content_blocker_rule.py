"""Generated from Smithy shape ``com.amazonaws.qbusiness#ContentBlockerRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.system_message_override


class ContentBlockerRule(TypedDict, closed=True):
    system_message_override: NotRequired[
        "capo_qbusiness.types.system_message_override.SystemMessageOverride"
    ]
    """<p>The configured custom message displayed to an end user informing them that they've used a blocked phrase during chat.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContentBlockerRule) -> dict:
    out: dict = {}
    if "system_message_override" in value:
        out["systemMessageOverride"] = value["system_message_override"]
    return out


def _deserialize_json(data: dict) -> ContentBlockerRule:
    out: ContentBlockerRule = {}  # type: ignore[typeddict-item]
    if data.get("systemMessageOverride") is not None:
        out["system_message_override"] = data["systemMessageOverride"]
    return out
