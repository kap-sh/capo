"""Generated from Smithy shape ``com.amazonaws.pinpoint#EventFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.event_dimensions
    import capo_pinpoint.types.filter_type


class EventFilter(TypedDict, closed=True):
    dimensions: NotRequired["capo_pinpoint.types.event_dimensions.EventDimensions"]
    """<p>The dimensions for the event filter to use for the campaign or the journey activity.</p>"""
    filter_type: NotRequired["capo_pinpoint.types.filter_type.FilterType"]
    """<p>The type of event that causes the campaign to be sent or the journey activity to be performed. Valid values are: SYSTEM, sends the campaign or performs the activity when a system event occurs; and, ENDPOINT, sends the campaign or performs the activity when an endpoint event (<link linkend="apps-application-id-events">Events resource</link>) occurs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EventFilter) -> dict:
    out: dict = {}
    if "dimensions" in value:
        import capo_pinpoint.types.event_dimensions

        out["Dimensions"] = capo_pinpoint.types.event_dimensions._serialize_json(
            value["dimensions"]
        )
    if "filter_type" in value:
        import capo_pinpoint.types.filter_type

        out["FilterType"] = capo_pinpoint.types.filter_type._serialize_json(
            value["filter_type"]
        )
    return out


def _deserialize_json(data: dict) -> EventFilter:
    out: EventFilter = {}  # type: ignore[typeddict-item]
    if data.get("Dimensions") is not None:
        import capo_pinpoint.types.event_dimensions

        out["dimensions"] = capo_pinpoint.types.event_dimensions._deserialize_json(
            data["Dimensions"]
        )
    if data.get("FilterType") is not None:
        import capo_pinpoint.types.filter_type

        out["filter_type"] = capo_pinpoint.types.filter_type._deserialize_json(
            data["FilterType"]
        )
    return out
