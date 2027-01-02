"""Generated from Smithy shape ``com.amazonaws.elbproxy#SubnetAndZoneList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.subnet_and_zone

SubnetAndZoneList: TypeAlias = list[
    "capo_elb_proxy.types.subnet_and_zone.SubnetAndZone"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SubnetAndZoneList:
    import capo_elb_proxy.types.subnet_and_zone

    out: SubnetAndZoneList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elb_proxy.types.subnet_and_zone._deserialize_cbor(item))
    return out
