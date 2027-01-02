"""Generated from Smithy shape ``com.amazonaws.ec2#LocalGatewayRouteTable``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway_id
    import capo_ec2.types.local_gateway_route_table_mode
    import capo_ec2.types.resource_arn
    import capo_ec2.types.state_reason
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class LocalGatewayRouteTable(TypedDict, closed=True):
    local_gateway_route_table_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the local gateway route table.</p>"""
    local_gateway_route_table_arn: NotRequired[
        "capo_ec2.types.resource_arn.ResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the local gateway route table.</p>"""
    local_gateway_id: NotRequired["capo_ec2.types.local_gateway_id.LocalGatewayId"]
    """<p>The ID of the local gateway.</p>"""
    outpost_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the Outpost.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the local gateway route table.</p>"""
    state: NotRequired["capo_ec2.types.string.String"]
    """<p>The state of the local gateway route table.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the local gateway route table.</p>"""
    mode: NotRequired[
        "capo_ec2.types.local_gateway_route_table_mode.LocalGatewayRouteTableMode"
    ]
    """<p>The mode of the local gateway route table.</p>"""
    state_reason: NotRequired["capo_ec2.types.state_reason.StateReason"]
    """<p>Information about the state change.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LocalGatewayRouteTable:
    out: LocalGatewayRouteTable = {}  # type: ignore[typeddict-item]
    child_local_gateway_route_table_id = el.find("localGatewayRouteTableId")
    if child_local_gateway_route_table_id is not None:
        out["local_gateway_route_table_id"] = str(
            child_local_gateway_route_table_id.text or ""
        )
    child_local_gateway_route_table_arn = el.find("localGatewayRouteTableArn")
    if child_local_gateway_route_table_arn is not None:
        out["local_gateway_route_table_arn"] = str(
            child_local_gateway_route_table_arn.text or ""
        )
    child_local_gateway_id = el.find("localGatewayId")
    if child_local_gateway_id is not None:
        out["local_gateway_id"] = str(child_local_gateway_id.text or "")
    child_outpost_arn = el.find("outpostArn")
    if child_outpost_arn is not None:
        out["outpost_arn"] = str(child_outpost_arn.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        out["state"] = str(child_state.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_mode = el.find("mode")
    if child_mode is not None:
        import capo_ec2.types.local_gateway_route_table_mode

        out["mode"] = (
            capo_ec2.types.local_gateway_route_table_mode._deserialize_ec2_query(
                child_mode
            )
        )
    child_state_reason = el.find("stateReason")
    if child_state_reason is not None:
        import capo_ec2.types.state_reason

        out["state_reason"] = capo_ec2.types.state_reason._deserialize_ec2_query(
            child_state_reason
        )
    return out
