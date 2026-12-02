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
def serialize_cbor(value: TagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_elb_proxy.types.tag_map

    out["tags"] = capo_elb_proxy.types.tag_map.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> TagResourceInput:
    out: TagResourceInput = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("tags") is not None:
        import capo_elb_proxy.types.tag_map

        out["tags"] = capo_elb_proxy.types.tag_map.deserialize_cbor(data["tags"])
    else:
        out["tags"] = {}
    return out
