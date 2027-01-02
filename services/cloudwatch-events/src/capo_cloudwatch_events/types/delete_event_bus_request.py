"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#DeleteEventBusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.event_bus_name


class DeleteEventBusRequest(TypedDict, closed=True):
    name: "capo_cloudwatch_events.types.event_bus_name.EventBusName"
    """<p>The name of the event bus to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteEventBusRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
