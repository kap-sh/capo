"""Generated from Smithy shape ``com.amazonaws.chime#ConversationRetentionSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.retention_days


class ConversationRetentionSettings(TypedDict, closed=True):
    retention_days: NotRequired["capo_chime.types.retention_days.RetentionDays"]
    """<p>The number of days for which to retain conversation messages.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConversationRetentionSettings) -> dict:
    out: dict = {}
    if "retention_days" in value:
        out["RetentionDays"] = value["retention_days"]
    return out


def _deserialize_json(data: dict) -> ConversationRetentionSettings:
    out: ConversationRetentionSettings = {}  # type: ignore[typeddict-item]
    if data.get("RetentionDays") is not None:
        out["retention_days"] = data["RetentionDays"]
    return out
