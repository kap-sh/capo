"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_cloudwatch_events.types.arn.Arn"
    """<p>The ARN of the EventBridge resource for which you want to view tags.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    return out
