"""Generated from Smithy shape ``com.amazonaws.elbproxy#SubnetAndZone``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.subnet_id


class SubnetAndZone(TypedDict, closed=True):
    subnet_id: "capo_elb_proxy.types.subnet_id.SubnetId"
    """The ID of the subnet."""
    zone_id: "str"
    """The ID of the Availability Zone."""
    zone_name: NotRequired["str"]
    """The name of the Availability Zone (for example, `us-east-1a`)."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SubnetAndZone) -> dict:
    out: dict = {}
    out["subnetId"] = value["subnet_id"]
    out["zoneId"] = value["zone_id"]
    if "zone_name" in value:
        out["zoneName"] = value["zone_name"]
    return out


def deserialize_cbor(data: dict) -> SubnetAndZone:
    out: SubnetAndZone = {}  # type: ignore[typeddict-item]
    if data.get("subnetId") is not None:
        out["subnet_id"] = data["subnetId"]
    else:
        out["subnet_id"] = ""
    if data.get("zoneId") is not None:
        out["zone_id"] = data["zoneId"]
    else:
        out["zone_id"] = ""
    if data.get("zoneName") is not None:
        out["zone_name"] = data["zoneName"]
    return out
