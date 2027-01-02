"""Generated from Smithy shape ``com.amazonaws.ec2#RouteTable``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.propagating_vgw_list
    import capo_ec2.types.route_list
    import capo_ec2.types.route_table_association_list
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class RouteTable(TypedDict, closed=True):
    associations: NotRequired[
        "capo_ec2.types.route_table_association_list.RouteTableAssociationList"
    ]
    """<p>The associations between the route table and your subnets or gateways.</p>"""
    propagating_vgws: NotRequired[
        "capo_ec2.types.propagating_vgw_list.PropagatingVgwList"
    ]
    """<p>Any virtual private gateway (VGW) propagating routes.</p>"""
    route_table_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the route table.</p>"""
    routes: NotRequired["capo_ec2.types.route_list.RouteList"]
    """<p>The routes in the route table.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags assigned to the route table.</p>"""
    vpc_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the VPC.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the route table.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RouteTable:
    out: RouteTable = {}  # type: ignore[typeddict-item]
    child_associations = el.find("associationSet")
    if child_associations is not None:
        import capo_ec2.types.route_table_association_list

        out["associations"] = (
            capo_ec2.types.route_table_association_list._deserialize_ec2_query(
                child_associations
            )
        )
    child_propagating_vgws = el.find("propagatingVgwSet")
    if child_propagating_vgws is not None:
        import capo_ec2.types.propagating_vgw_list

        out["propagating_vgws"] = (
            capo_ec2.types.propagating_vgw_list._deserialize_ec2_query(
                child_propagating_vgws
            )
        )
    child_route_table_id = el.find("routeTableId")
    if child_route_table_id is not None:
        out["route_table_id"] = str(child_route_table_id.text or "")
    child_routes = el.find("routeSet")
    if child_routes is not None:
        import capo_ec2.types.route_list

        out["routes"] = capo_ec2.types.route_list._deserialize_ec2_query(child_routes)
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_vpc_id = el.find("vpcId")
    if child_vpc_id is not None:
        out["vpc_id"] = str(child_vpc_id.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    return out
