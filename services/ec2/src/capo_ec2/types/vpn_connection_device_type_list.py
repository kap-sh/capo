"""Generated from Smithy shape ``com.amazonaws.ec2#VpnConnectionDeviceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpn_connection_device_type

VpnConnectionDeviceTypeList: TypeAlias = list[
    "capo_ec2.types.vpn_connection_device_type.VpnConnectionDeviceType"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpnConnectionDeviceTypeList:
    import capo_ec2.types.vpn_connection_device_type

    out: VpnConnectionDeviceTypeList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.vpn_connection_device_type._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VpnConnectionDeviceTypeList:
    import capo_ec2.types.vpn_connection_device_type

    out: VpnConnectionDeviceTypeList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.vpn_connection_device_type._deserialize_ec2_query(child)
        )
    return out
