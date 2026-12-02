"""Generated from Smithy shape ``com.amazonaws.elbproxy#SubnetDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.subnet_details

SubnetDetailsList: TypeAlias = list["capo_elb_proxy.types.subnet_details.SubnetDetails"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SubnetDetailsList) -> list:
    import capo_elb_proxy.types.subnet_details

    out: list = []
    for item in value:
        out.append(capo_elb_proxy.types.subnet_details.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> SubnetDetailsList:
    import capo_elb_proxy.types.subnet_details

    out: SubnetDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elb_proxy.types.subnet_details.deserialize_cbor(item))
    return out
