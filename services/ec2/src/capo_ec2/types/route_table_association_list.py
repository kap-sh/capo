"""Generated from Smithy shape ``com.amazonaws.ec2#RouteTableAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.route_table_association

RouteTableAssociationList: TypeAlias = list[
    "capo_ec2.types.route_table_association.RouteTableAssociation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RouteTableAssociationList:
    import capo_ec2.types.route_table_association

    out: RouteTableAssociationList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.route_table_association._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> RouteTableAssociationList:
    import capo_ec2.types.route_table_association

    out: RouteTableAssociationList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.route_table_association._deserialize_ec2_query(child))
    return out
