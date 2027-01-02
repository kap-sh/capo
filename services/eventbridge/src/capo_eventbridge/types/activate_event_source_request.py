"""Generated from Smithy shape ``com.amazonaws.eventbridge#ActivateEventSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.event_source_name


class ActivateEventSourceRequest(TypedDict, closed=True):
    name: "capo_eventbridge.types.event_source_name.EventSourceName"
    """<p>The name of the partner event source to activate.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ActivateEventSourceRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
