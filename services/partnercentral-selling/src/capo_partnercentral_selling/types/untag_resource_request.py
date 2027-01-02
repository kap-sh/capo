"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.tag_key_list
    import capo_partnercentral_selling.types.taggable_resource_arn


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_partnercentral_selling.types.taggable_resource_arn.TaggableResourceArn"
    )
    """<p>The Amazon Resource Name (ARN) of the resource that you want to untag.</p>"""
    tag_keys: "capo_partnercentral_selling.types.tag_key_list.TagKeyList"
    """<p>The keys of the key-value pairs for the tag or tags you want to remove from the specified resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_partnercentral_selling.types.tag_key_list

    out["TagKeys"] = (
        capo_partnercentral_selling.types.tag_key_list._serialize_aws_json_1_0(
            value["tag_keys"]
        )
    )
    return out
