"""Generated from Smithy shape ``com.amazonaws.ec2#RouteTableList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.route_table

RouteTableList: TypeAlias = list["capo_ec2.types.route_table.RouteTable"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RouteTableList:
    import capo_ec2.types.route_table

    out: RouteTableList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.route_table._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> RouteTableList:
    import capo_ec2.types.route_table

    out: RouteTableList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.route_table._deserialize_ec2_query(child))
    return out
