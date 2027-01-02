"""Generated from Smithy shape ``com.amazonaws.pinpoint#SimpleCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.event_condition
    import capo_pinpoint.types.segment_condition
    import capo_pinpoint.types.segment_dimensions


class SimpleCondition(TypedDict, closed=True):
    event_condition: NotRequired["capo_pinpoint.types.event_condition.EventCondition"]
    """<p>The dimension settings for the event that's associated with the activity.</p>"""
    segment_condition: NotRequired[
        "capo_pinpoint.types.segment_condition.SegmentCondition"
    ]
    """<p>The segment that's associated with the activity.</p>"""
    segment_dimensions: NotRequired[
        "capo_pinpoint.types.segment_dimensions.SegmentDimensions"
    ]
    """<p>The dimension settings for the segment that's associated with the activity.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SimpleCondition) -> dict:
    out: dict = {}
    if "event_condition" in value:
        import capo_pinpoint.types.event_condition

        out["EventCondition"] = capo_pinpoint.types.event_condition._serialize_json(
            value["event_condition"]
        )
    if "segment_condition" in value:
        import capo_pinpoint.types.segment_condition

        out["SegmentCondition"] = capo_pinpoint.types.segment_condition._serialize_json(
            value["segment_condition"]
        )
    if "segment_dimensions" in value:
        import capo_pinpoint.types.segment_dimensions

        out["segmentDimensions"] = (
            capo_pinpoint.types.segment_dimensions._serialize_json(
                value["segment_dimensions"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SimpleCondition:
    out: SimpleCondition = {}  # type: ignore[typeddict-item]
    if data.get("EventCondition") is not None:
        import capo_pinpoint.types.event_condition

        out["event_condition"] = capo_pinpoint.types.event_condition._deserialize_json(
            data["EventCondition"]
        )
    if data.get("SegmentCondition") is not None:
        import capo_pinpoint.types.segment_condition

        out["segment_condition"] = (
            capo_pinpoint.types.segment_condition._deserialize_json(
                data["SegmentCondition"]
            )
        )
    if data.get("segmentDimensions") is not None:
        import capo_pinpoint.types.segment_dimensions

        out["segment_dimensions"] = (
            capo_pinpoint.types.segment_dimensions._deserialize_json(
                data["segmentDimensions"]
            )
        )
    return out
