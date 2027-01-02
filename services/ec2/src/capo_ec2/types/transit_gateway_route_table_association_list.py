"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayRouteTableAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_route_table_association

TransitGatewayRouteTableAssociationList: TypeAlias = list[
    "capo_ec2.types.transit_gateway_route_table_association.TransitGatewayRouteTableAssociation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayRouteTableAssociationList:
    import capo_ec2.types.transit_gateway_route_table_association

    out: TransitGatewayRouteTableAssociationList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.transit_gateway_route_table_association._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> TransitGatewayRouteTableAssociationList:
    import capo_ec2.types.transit_gateway_route_table_association

    out: TransitGatewayRouteTableAssociationList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.transit_gateway_route_table_association._deserialize_ec2_query(
                child
            )
        )
    return out
