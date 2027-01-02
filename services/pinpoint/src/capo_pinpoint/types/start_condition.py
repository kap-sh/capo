"""Generated from Smithy shape ``com.amazonaws.pinpoint#StartCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.event_start_condition
    import capo_pinpoint.types.segment_condition


class StartCondition(TypedDict, closed=True):
    description: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The custom description of the condition.</p>"""
    event_start_condition: NotRequired[
        "capo_pinpoint.types.event_start_condition.EventStartCondition"
    ]
    segment_start_condition: NotRequired[
        "capo_pinpoint.types.segment_condition.SegmentCondition"
    ]
    """<p>The segment that's associated with the first activity in the journey. This segment determines which users are participants in the journey.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartCondition) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    if "event_start_condition" in value:
        import capo_pinpoint.types.event_start_condition

        out["EventStartCondition"] = (
            capo_pinpoint.types.event_start_condition._serialize_json(
                value["event_start_condition"]
            )
        )
    if "segment_start_condition" in value:
        import capo_pinpoint.types.segment_condition

        out["SegmentStartCondition"] = (
            capo_pinpoint.types.segment_condition._serialize_json(
                value["segment_start_condition"]
            )
        )
    return out


def _deserialize_json(data: dict) -> StartCondition:
    out: StartCondition = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("EventStartCondition") is not None:
        import capo_pinpoint.types.event_start_condition

        out["event_start_condition"] = (
            capo_pinpoint.types.event_start_condition._deserialize_json(
                data["EventStartCondition"]
            )
        )
    if data.get("SegmentStartCondition") is not None:
        import capo_pinpoint.types.segment_condition

        out["segment_start_condition"] = (
            capo_pinpoint.types.segment_condition._deserialize_json(
                data["SegmentStartCondition"]
            )
        )
    return out
