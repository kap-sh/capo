"""Generated from Smithy shape ``com.amazonaws.pinpoint#RecencyDimension``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.duration
    import capo_pinpoint.types.recency_type


class RecencyDimension(TypedDict, closed=True):
    duration: NotRequired["capo_pinpoint.types.duration.Duration"]
    """<p>The duration to use when determining whether an endpoint is active or inactive.</p>"""
    recency_type: NotRequired["capo_pinpoint.types.recency_type.RecencyType"]
    """<p>The type of recency dimension to use for the segment. Valid values are: ACTIVE, endpoints that were active within the specified duration are included in the segment; and, INACTIVE, endpoints that weren't active within the specified duration are included in the segment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecencyDimension) -> dict:
    out: dict = {}
    if "duration" in value:
        import capo_pinpoint.types.duration

        out["Duration"] = capo_pinpoint.types.duration._serialize_json(
            value["duration"]
        )
    if "recency_type" in value:
        import capo_pinpoint.types.recency_type

        out["RecencyType"] = capo_pinpoint.types.recency_type._serialize_json(
            value["recency_type"]
        )
    return out


def _deserialize_json(data: dict) -> RecencyDimension:
    out: RecencyDimension = {}  # type: ignore[typeddict-item]
    if data.get("Duration") is not None:
        import capo_pinpoint.types.duration

        out["duration"] = capo_pinpoint.types.duration._deserialize_json(
            data["Duration"]
        )
    if data.get("RecencyType") is not None:
        import capo_pinpoint.types.recency_type

        out["recency_type"] = capo_pinpoint.types.recency_type._deserialize_json(
            data["RecencyType"]
        )
    return out
