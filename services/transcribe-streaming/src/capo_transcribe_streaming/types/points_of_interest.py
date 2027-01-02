"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#PointsOfInterest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.timestamp_ranges


class PointsOfInterest(TypedDict, closed=True):
    timestamp_ranges: NotRequired[
        "capo_transcribe_streaming.types.timestamp_ranges.TimestampRanges"
    ]
    """<p>Contains the timestamp ranges (start time through end time) of matched categories and rules.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PointsOfInterest:
    out: PointsOfInterest = {}  # type: ignore[typeddict-item]
    if data.get("TimestampRanges") is not None:
        import capo_transcribe_streaming.types.timestamp_ranges

        out["timestamp_ranges"] = (
            capo_transcribe_streaming.types.timestamp_ranges._deserialize_json(
                data["TimestampRanges"]
            )
        )
    return out
