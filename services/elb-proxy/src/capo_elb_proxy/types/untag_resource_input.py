"""Generated from Smithy shape ``com.amazonaws.elbproxy#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.amazon_resource_name
    import capo_elb_proxy.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_elb_proxy.types.amazon_resource_name.AmazonResourceName"
    """The Amazon Resource Name (ARN) of the resource."""
    tag_keys: "capo_elb_proxy.types.tag_key_list.TagKeyList"
    """The tag keys of the tags to remove."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_elb_proxy.types.tag_key_list

    out["tagKeys"] = capo_elb_proxy.types.tag_key_list._serialize_cbor(
        value["tag_keys"]
    )
    return out
