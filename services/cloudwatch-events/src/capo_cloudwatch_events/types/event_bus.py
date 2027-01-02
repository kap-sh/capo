"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#EventBus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.string


class EventBus(TypedDict, closed=True):
    name: NotRequired["capo_cloudwatch_events.types.string.String"]
    """<p>The name of the event bus.</p>"""
    arn: NotRequired["capo_cloudwatch_events.types.string.String"]
    """<p>The ARN of the event bus.</p>"""
    policy: NotRequired["capo_cloudwatch_events.types.string.String"]
    """<p>The permissions policy of the event bus, describing which other Amazon Web Services accounts can write events to this event bus.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EventBus:
    out: EventBus = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Policy") is not None:
        out["policy"] = data["Policy"]
    return out
