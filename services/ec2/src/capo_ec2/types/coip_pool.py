"""Generated from Smithy shape ``com.amazonaws.ec2#CoipPool``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipv4_pool_coip_id
    import capo_ec2.types.local_gateway_routetable_id
    import capo_ec2.types.resource_arn
    import capo_ec2.types.tag_list
    import capo_ec2.types.value_string_list


class CoipPool(TypedDict, closed=True):
    pool_id: NotRequired["capo_ec2.types.ipv4_pool_coip_id.Ipv4PoolCoipId"]
    """<p>The ID of the address pool.</p>"""
    pool_cidrs: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The address ranges of the address pool.</p>"""
    local_gateway_route_table_id: NotRequired[
        "capo_ec2.types.local_gateway_routetable_id.LocalGatewayRoutetableId"
    ]
    """<p>The ID of the local gateway route table.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags.</p>"""
    pool_arn: NotRequired["capo_ec2.types.resource_arn.ResourceArn"]
    """<p>The ARN of the address pool.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CoipPool:
    out: CoipPool = {}  # type: ignore[typeddict-item]
    child_pool_id = el.find("poolId")
    if child_pool_id is not None:
        out["pool_id"] = str(child_pool_id.text or "")
    child_pool_cidrs = el.find("poolCidrSet")
    if child_pool_cidrs is not None:
        import capo_ec2.types.value_string_list

        out["pool_cidrs"] = capo_ec2.types.value_string_list._deserialize_ec2_query(
            child_pool_cidrs
        )
    child_local_gateway_route_table_id = el.find("localGatewayRouteTableId")
    if child_local_gateway_route_table_id is not None:
        out["local_gateway_route_table_id"] = str(
            child_local_gateway_route_table_id.text or ""
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_pool_arn = el.find("poolArn")
    if child_pool_arn is not None:
        out["pool_arn"] = str(child_pool_arn.text or "")
    return out
