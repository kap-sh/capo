"""Generated from Smithy shape ``com.amazonaws.ec2#LocalGatewaySet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway

LocalGatewaySet: TypeAlias = list["capo_ec2.types.local_gateway.LocalGateway"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LocalGatewaySet:
    import capo_ec2.types.local_gateway

    out: LocalGatewaySet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.local_gateway._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> LocalGatewaySet:
    import capo_ec2.types.local_gateway

    out: LocalGatewaySet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.local_gateway._deserialize_ec2_query(child))
    return out
