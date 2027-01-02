"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.resource_arn
    import capo_global_accelerator.types.tag_keys


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_global_accelerator.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the Global Accelerator resource to remove tags from. An ARN uniquely identifies a resource.</p>"""
    tag_keys: "capo_global_accelerator.types.tag_keys.TagKeys"
    """<p>The tag key pairs that you want to remove from the specified resources.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_global_accelerator.types.tag_keys

    out["TagKeys"] = capo_global_accelerator.types.tag_keys._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out
