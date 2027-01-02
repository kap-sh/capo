"""Generated from Smithy shape ``com.amazonaws.connect#Expiry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.duration_in_seconds
    import capo_connect.types.timestamp


class Expiry(TypedDict, closed=True):
    duration_in_seconds: NotRequired[
        "capo_connect.types.duration_in_seconds.DurationInSeconds"
    ]
    """<p>The number of seconds to wait before expiring the routing step.</p>"""
    expiry_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp indicating when the routing step expires.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Expiry:
    out: Expiry = {}  # type: ignore[typeddict-item]
    if data.get("DurationInSeconds") is not None:
        out["duration_in_seconds"] = data["DurationInSeconds"]
    if data.get("ExpiryTimestamp") is not None:
        import capo_connect.types.timestamp

        out["expiry_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["ExpiryTimestamp"]
        )
    return out
