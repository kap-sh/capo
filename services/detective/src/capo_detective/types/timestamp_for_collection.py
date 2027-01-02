"""Generated from Smithy shape ``com.amazonaws.detective#TimestampForCollection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.timestamp


class TimestampForCollection(TypedDict, closed=True):
    timestamp: NotRequired["capo_detective.types.timestamp.Timestamp"]
    """<p>The data and time when data collection began for a source package. The value is an ISO8601 formatted string. For example, <code>2021-08-18T16:35:56.284Z</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TimestampForCollection:
    out: TimestampForCollection = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        import capo_detective.types.timestamp

        out["timestamp"] = capo_detective.types.timestamp._deserialize_json(
            data["Timestamp"]
        )
    return out
