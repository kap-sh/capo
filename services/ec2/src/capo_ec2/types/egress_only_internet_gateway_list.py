"""Generated from Smithy shape ``com.amazonaws.ec2#EgressOnlyInternetGatewayList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.egress_only_internet_gateway

EgressOnlyInternetGatewayList: TypeAlias = list[
    "capo_ec2.types.egress_only_internet_gateway.EgressOnlyInternetGateway"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> EgressOnlyInternetGatewayList:
    import capo_ec2.types.egress_only_internet_gateway

    out: EgressOnlyInternetGatewayList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.egress_only_internet_gateway._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> EgressOnlyInternetGatewayList:
    import capo_ec2.types.egress_only_internet_gateway

    out: EgressOnlyInternetGatewayList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.egress_only_internet_gateway._deserialize_ec2_query(child)
        )
    return out
