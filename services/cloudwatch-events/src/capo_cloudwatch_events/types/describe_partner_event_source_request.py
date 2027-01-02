"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#DescribePartnerEventSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.event_source_name


class DescribePartnerEventSourceRequest(TypedDict, closed=True):
    name: "capo_cloudwatch_events.types.event_source_name.EventSourceName"
    """<p>The name of the event source to display.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribePartnerEventSourceRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
