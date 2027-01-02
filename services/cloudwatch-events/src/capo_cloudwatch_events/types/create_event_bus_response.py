"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#CreateEventBusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.string


class CreateEventBusResponse(TypedDict, closed=True):
    event_bus_arn: NotRequired["capo_cloudwatch_events.types.string.String"]
    """<p>The ARN of the new event bus.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateEventBusResponse:
    out: CreateEventBusResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventBusArn") is not None:
        out["event_bus_arn"] = data["EventBusArn"]
    return out
