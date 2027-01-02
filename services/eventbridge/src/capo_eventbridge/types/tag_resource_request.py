"""Generated from Smithy shape ``com.amazonaws.eventbridge#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.arn
    import capo_eventbridge.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_eventbridge.types.arn.Arn"
    """<p>The ARN of the EventBridge resource that you're adding tags to.</p>"""
    tags: "capo_eventbridge.types.tag_list.TagList"
    """<p>The list of key-value pairs to associate with the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_eventbridge.types.tag_list

    out["Tags"] = capo_eventbridge.types.tag_list._serialize_aws_json_1_1(value["tags"])
    return out
