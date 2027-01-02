"""Generated from Smithy shape ``com.amazonaws.ec2#InternetGatewayList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.internet_gateway

InternetGatewayList: TypeAlias = list["capo_ec2.types.internet_gateway.InternetGateway"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InternetGatewayList:
    import capo_ec2.types.internet_gateway

    out: InternetGatewayList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.internet_gateway._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> InternetGatewayList:
    import capo_ec2.types.internet_gateway

    out: InternetGatewayList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.internet_gateway._deserialize_ec2_query(child))
    return out
