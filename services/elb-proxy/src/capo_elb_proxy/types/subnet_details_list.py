"""Generated from Smithy shape ``com.amazonaws.elbproxy#SubnetDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.subnet_details

SubnetDetailsList: TypeAlias = list["capo_elb_proxy.types.subnet_details.SubnetDetails"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SubnetDetailsList) -> list:
    import capo_elb_proxy.types.subnet_details

    out: list = []
    for item in value:
        out.append(capo_elb_proxy.types.subnet_details._serialize_cbor(item))
    return out
