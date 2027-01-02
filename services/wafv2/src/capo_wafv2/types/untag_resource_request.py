"""Generated from Smithy shape ``com.amazonaws.wafv2#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.resource_arn
    import capo_wafv2.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_wafv2.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tag_keys: "capo_wafv2.types.tag_key_list.TagKeyList"
    """<p>An array of keys identifying the tags to disassociate from the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_wafv2.types.tag_key_list

    out["TagKeys"] = capo_wafv2.types.tag_key_list._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out
