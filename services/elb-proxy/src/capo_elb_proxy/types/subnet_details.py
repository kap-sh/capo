"""Generated from Smithy shape ``com.amazonaws.elbproxy#SubnetDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.subnet_id


class SubnetDetails(TypedDict, closed=True):
    subnet_id: "capo_elb_proxy.types.subnet_id.SubnetId"
    """The ID of the subnet."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SubnetDetails) -> dict:
    out: dict = {}
    out["subnetId"] = value["subnet_id"]
    return out
