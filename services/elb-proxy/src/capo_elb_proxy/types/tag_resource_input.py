"""Generated from Smithy shape ``com.amazonaws.elbproxy#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.amazon_resource_name
    import capo_elb_proxy.types.tag_map


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_elb_proxy.types.amazon_resource_name.AmazonResourceName"
    """The Amazon Resource Name (ARN) of the resource."""
    tags: "capo_elb_proxy.types.tag_map.TagMap"
    """The tags for the resource."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_elb_proxy.types.tag_map

    out["tags"] = capo_elb_proxy.types.tag_map._serialize_cbor(value["tags"])
    return out
