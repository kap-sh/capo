"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#DescribePartnerEventSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.string


class DescribePartnerEventSourceResponse(TypedDict, closed=True):
    arn: NotRequired["capo_cloudwatch_events.types.string.String"]
    """<p>The ARN of the event source.</p>"""
    name: NotRequired["capo_cloudwatch_events.types.string.String"]
    """<p>The name of the event source.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribePartnerEventSourceResponse:
    out: DescribePartnerEventSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
