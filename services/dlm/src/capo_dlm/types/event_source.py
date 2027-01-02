"""Generated from Smithy shape ``com.amazonaws.dlm#EventSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.event_parameters
    import capo_dlm.types.event_source_values


class EventSource(TypedDict, closed=True):
    type: NotRequired["capo_dlm.types.event_source_values.EventSourceValues"]
    """<p>The source of the event. Currently only managed Amazon EventBridge (formerly known as Amazon CloudWatch) events are supported.</p>"""
    parameters: NotRequired["capo_dlm.types.event_parameters.EventParameters"]
    """<p>Information about the event.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EventSource) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_dlm.types.event_source_values

        out["Type"] = capo_dlm.types.event_source_values._serialize_json(value["type"])
    if "parameters" in value:
        import capo_dlm.types.event_parameters

        out["Parameters"] = capo_dlm.types.event_parameters._serialize_json(
            value["parameters"]
        )
    return out


def _deserialize_json(data: dict) -> EventSource:
    out: EventSource = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_dlm.types.event_source_values

        out["type"] = capo_dlm.types.event_source_values._deserialize_json(data["Type"])
    if data.get("Parameters") is not None:
        import capo_dlm.types.event_parameters

        out["parameters"] = capo_dlm.types.event_parameters._deserialize_json(
            data["Parameters"]
        )
    return out
