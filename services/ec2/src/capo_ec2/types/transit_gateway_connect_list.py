"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayConnectList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_connect

TransitGatewayConnectList: TypeAlias = list[
    "capo_ec2.types.transit_gateway_connect.TransitGatewayConnect"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayConnectList:
    import capo_ec2.types.transit_gateway_connect

    out: TransitGatewayConnectList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.transit_gateway_connect._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> TransitGatewayConnectList:
    import capo_ec2.types.transit_gateway_connect

    out: TransitGatewayConnectList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.transit_gateway_connect._deserialize_ec2_query(child))
    return out
