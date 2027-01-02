"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayPrefixListReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.prefix_list_resource_id
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_prefix_list_attachment
    import capo_ec2.types.transit_gateway_prefix_list_reference_state
    import capo_ec2.types.transit_gateway_route_table_id


class TransitGatewayPrefixListReference(TypedDict, closed=True):
    transit_gateway_route_table_id: NotRequired[
        "capo_ec2.types.transit_gateway_route_table_id.TransitGatewayRouteTableId"
    ]
    """<p>The ID of the transit gateway route table.</p>"""
    prefix_list_id: NotRequired[
        "capo_ec2.types.prefix_list_resource_id.PrefixListResourceId"
    ]
    """<p>The ID of the prefix list.</p>"""
    prefix_list_owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the prefix list owner.</p>"""
    state: NotRequired[
        "capo_ec2.types.transit_gateway_prefix_list_reference_state.TransitGatewayPrefixListReferenceState"
    ]
    """<p>The state of the prefix list reference.</p>"""
    blackhole: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether traffic that matches this route is dropped.</p>"""
    transit_gateway_attachment: NotRequired[
        "capo_ec2.types.transit_gateway_prefix_list_attachment.TransitGatewayPrefixListAttachment"
    ]
    """<p>Information about the transit gateway attachment.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayPrefixListReference:
    out: TransitGatewayPrefixListReference = {}  # type: ignore[typeddict-item]
    child_transit_gateway_route_table_id = el.find("transitGatewayRouteTableId")
    if child_transit_gateway_route_table_id is not None:
        out["transit_gateway_route_table_id"] = str(
            child_transit_gateway_route_table_id.text or ""
        )
    child_prefix_list_id = el.find("prefixListId")
    if child_prefix_list_id is not None:
        out["prefix_list_id"] = str(child_prefix_list_id.text or "")
    child_prefix_list_owner_id = el.find("prefixListOwnerId")
    if child_prefix_list_owner_id is not None:
        out["prefix_list_owner_id"] = str(child_prefix_list_owner_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.transit_gateway_prefix_list_reference_state

        out["state"] = (
            capo_ec2.types.transit_gateway_prefix_list_reference_state._deserialize_ec2_query(
                child_state
            )
        )
    child_blackhole = el.find("blackhole")
    if child_blackhole is not None:
        out["blackhole"] = (child_blackhole.text or "").lower() == "true"
    child_transit_gateway_attachment = el.find("transitGatewayAttachment")
    if child_transit_gateway_attachment is not None:
        import capo_ec2.types.transit_gateway_prefix_list_attachment

        out["transit_gateway_attachment"] = (
            capo_ec2.types.transit_gateway_prefix_list_attachment._deserialize_ec2_query(
                child_transit_gateway_attachment
            )
        )
    return out
