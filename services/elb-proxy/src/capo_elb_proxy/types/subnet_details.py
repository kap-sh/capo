"""Generated from Smithy shape ``com.amazonaws.elbproxy#SubnetDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.subnet_id


class SubnetDetails(TypedDict, closed=True):
    subnet_id: "capo_elb_proxy.types.subnet_id.SubnetId"
    """The ID of the subnet."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SubnetDetails) -> dict:
    out: dict = {}
    out["subnetId"] = value["subnet_id"]
    return out


def deserialize_cbor(data: dict) -> SubnetDetails:
    out: SubnetDetails = {}  # type: ignore[typeddict-item]
    if data.get("subnetId") is not None:
        out["subnet_id"] = data["subnetId"]
    else:
        out["subnet_id"] = ""
    return out
