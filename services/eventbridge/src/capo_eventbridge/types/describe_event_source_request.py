"""Generated from Smithy shape ``com.amazonaws.eventbridge#DescribeEventSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.event_source_name


class DescribeEventSourceRequest(TypedDict, closed=True):
    name: "capo_eventbridge.types.event_source_name.EventSourceName"
    """<p>The name of the partner event source to display the details of.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeEventSourceRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
