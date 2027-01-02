"""Generated from Smithy shape ``com.amazonaws.connect#CustomerVoiceActivity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.timestamp


class CustomerVoiceActivity(TypedDict, closed=True):
    greeting_start_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>Timestamp that measures the beginning of the customer greeting from an outbound voice call.</p>"""
    greeting_end_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>Timestamp that measures the end of the customer greeting from an outbound voice call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomerVoiceActivity:
    out: CustomerVoiceActivity = {}  # type: ignore[typeddict-item]
    if data.get("GreetingStartTimestamp") is not None:
        import capo_connect.types.timestamp

        out["greeting_start_timestamp"] = (
            capo_connect.types.timestamp._deserialize_json(
                data["GreetingStartTimestamp"]
            )
        )
    if data.get("GreetingEndTimestamp") is not None:
        import capo_connect.types.timestamp

        out["greeting_end_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["GreetingEndTimestamp"]
        )
    return out
