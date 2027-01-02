"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#DescribeEventBusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.string


class DescribeEventBusResponse(TypedDict, closed=True):
    name: NotRequired["capo_cloudwatch_events.types.string.String"]
    """<p>The name of the event bus. Currently, this is always <code>default</code>.</p>"""
    arn: NotRequired["capo_cloudwatch_events.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the account permitted to write events to the current account.</p>"""
    policy: NotRequired["capo_cloudwatch_events.types.string.String"]
    """<p>The policy that enables the external account to send events to your account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEventBusResponse:
    out: DescribeEventBusResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Policy") is not None:
        out["policy"] = data["Policy"]
    return out
