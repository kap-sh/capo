"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.tag_key_list
    import capo_partnercentral_channel.types.taggable_arn


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_partnercentral_channel.types.taggable_arn.TaggableArn"
    """<p>The Amazon Resource Name (ARN) of the resource to remove tags from.</p>"""
    tag_keys: "capo_partnercentral_channel.types.tag_key_list.TagKeyList"
    """<p>The keys of the tags to remove from the resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_partnercentral_channel.types.tag_key_list

    out["tagKeys"] = (
        capo_partnercentral_channel.types.tag_key_list._serialize_aws_json_1_0(
            value["tag_keys"]
        )
    )
    return out
