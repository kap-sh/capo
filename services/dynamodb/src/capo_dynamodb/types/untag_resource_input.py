"""Generated from Smithy shape ``com.amazonaws.dynamodb#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.resource_arn_string
    import capo_dynamodb.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_dynamodb.types.resource_arn_string.ResourceArnString"
    """<p>The DynamoDB resource that the tags will be removed from. This value is an Amazon Resource Name (ARN).</p>"""
    tag_keys: "capo_dynamodb.types.tag_key_list.TagKeyList"
    """<p>A list of tag keys. Existing tags of the resource whose keys are members of this list will be removed from the DynamoDB resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagResourceInput) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_dynamodb.types.tag_key_list

    out["TagKeys"] = capo_dynamodb.types.tag_key_list._serialize_aws_json_1_0(
        value["tag_keys"]
    )
    return out
