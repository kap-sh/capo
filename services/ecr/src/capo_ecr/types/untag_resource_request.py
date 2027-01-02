"""Generated from Smithy shape ``com.amazonaws.ecr#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.arn
    import capo_ecr.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_ecr.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource from which to remove tags. Currently, the only supported resource is an Amazon ECR repository.</p>"""
    tag_keys: "capo_ecr.types.tag_key_list.TagKeyList"
    """<p>The keys of the tags to be removed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_ecr.types.tag_key_list

    out["tagKeys"] = capo_ecr.types.tag_key_list._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out
