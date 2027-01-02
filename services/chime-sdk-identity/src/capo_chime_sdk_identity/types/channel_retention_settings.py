"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#ChannelRetentionSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.retention_days


class ChannelRetentionSettings(TypedDict, closed=True):
    retention_days: NotRequired[
        "capo_chime_sdk_identity.types.retention_days.RetentionDays"
    ]
    """<p>The time in days to retain the messages in a channel.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelRetentionSettings) -> dict:
    out: dict = {}
    if "retention_days" in value:
        out["RetentionDays"] = value["retention_days"]
    return out


def _deserialize_json(data: dict) -> ChannelRetentionSettings:
    out: ChannelRetentionSettings = {}  # type: ignore[typeddict-item]
    if data.get("RetentionDays") is not None:
        out["retention_days"] = data["RetentionDays"]
    return out
