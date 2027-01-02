"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#TerminationHealth``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.iso8601_timestamp
    import capo_chime_sdk_voice.types.string


class TerminationHealth(TypedDict, closed=True):
    timestamp: NotRequired[
        "capo_chime_sdk_voice.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The timestamp, in ISO 8601 format.</p>"""
    source: NotRequired["capo_chime_sdk_voice.types.string.String"]
    """<p>The source IP address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TerminationHealth:
    out: TerminationHealth = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        import capo_chime_sdk_voice.types.iso8601_timestamp

        out["timestamp"] = (
            capo_chime_sdk_voice.types.iso8601_timestamp._deserialize_json(
                data["Timestamp"]
            )
        )
    if data.get("Source") is not None:
        out["source"] = data["Source"]
    return out
