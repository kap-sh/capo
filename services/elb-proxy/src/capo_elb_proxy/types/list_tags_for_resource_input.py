"""Generated from Smithy shape ``com.amazonaws.elbproxy#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.amazon_resource_name


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_elb_proxy.types.amazon_resource_name.AmazonResourceName"
    """The Amazon Resource Name (ARN) of the resource."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    return out


def deserialize_cbor(data: dict) -> ListTagsForResourceInput:
    out: ListTagsForResourceInput = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    return out
