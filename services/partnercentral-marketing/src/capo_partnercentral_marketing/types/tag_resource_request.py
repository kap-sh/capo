"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.tag_list
    import capo_partnercentral_marketing.types.taggable_resource_arn


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_partnercentral_marketing.types.taggable_resource_arn.TaggableResourceArn"
    )
    """The ARN of the resource to tag."""
    tags: "capo_partnercentral_marketing.types.tag_list.TagList"
    """The tags to add or replace."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_partnercentral_marketing.types.tag_list

    out["Tags"] = capo_partnercentral_marketing.types.tag_list._serialize_cbor(
        value["tags"]
    )
    return out
