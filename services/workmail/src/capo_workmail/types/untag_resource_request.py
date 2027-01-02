"""Generated from Smithy shape ``com.amazonaws.workmail#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.amazon_resource_name
    import capo_workmail.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_workmail.types.amazon_resource_name.AmazonResourceName"
    """<p>The resource ARN.</p>"""
    tag_keys: "capo_workmail.types.tag_key_list.TagKeyList"
    """<p>The tag keys.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_workmail.types.tag_key_list

    out["TagKeys"] = capo_workmail.types.tag_key_list._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out
