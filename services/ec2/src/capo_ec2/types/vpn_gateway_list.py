"""Generated from Smithy shape ``com.amazonaws.ec2#VpnGatewayList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpn_gateway

VpnGatewayList: TypeAlias = list["capo_ec2.types.vpn_gateway.VpnGateway"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpnGatewayList:
    import capo_ec2.types.vpn_gateway

    out: VpnGatewayList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.vpn_gateway._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> VpnGatewayList:
    import capo_ec2.types.vpn_gateway

    out: VpnGatewayList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.vpn_gateway._deserialize_ec2_query(child))
    return out
