"""Generated from Smithy shape ``com.amazonaws.elbproxy#SecurityGroupDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.security_group_details

SecurityGroupDetailsList: TypeAlias = list[
    "capo_elb_proxy.types.security_group_details.SecurityGroupDetails"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SecurityGroupDetailsList) -> list:
    import capo_elb_proxy.types.security_group_details

    out: list = []
    for item in value:
        out.append(capo_elb_proxy.types.security_group_details._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> SecurityGroupDetailsList:
    import capo_elb_proxy.types.security_group_details

    out: SecurityGroupDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elb_proxy.types.security_group_details._deserialize_cbor(item))
    return out
