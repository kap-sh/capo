"""Generated from Smithy shape ``com.amazonaws.dynamodb#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.resource_arn_string
    import capo_dynamodb.types.tag_list


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_dynamodb.types.resource_arn_string.ResourceArnString"
    """<p>Identifies the Amazon DynamoDB resource to which tags should be added. This value is an Amazon Resource Name (ARN).</p>"""
    tags: "capo_dynamodb.types.tag_list.TagList"
    """<p>The tags to be assigned to the Amazon DynamoDB resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagResourceInput) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_dynamodb.types.tag_list

    out["Tags"] = capo_dynamodb.types.tag_list._serialize_aws_json_1_0(value["tags"])
    return out
