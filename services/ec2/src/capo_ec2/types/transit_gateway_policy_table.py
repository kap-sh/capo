"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayPolicyTable``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.date_time
    import capo_ec2.types.tag_list
    import capo_ec2.types.transit_gateway_id
    import capo_ec2.types.transit_gateway_policy_table_id
    import capo_ec2.types.transit_gateway_policy_table_state


class TransitGatewayPolicyTable(TypedDict, closed=True):
    transit_gateway_policy_table_id: NotRequired[
        "capo_ec2.types.transit_gateway_policy_table_id.TransitGatewayPolicyTableId"
    ]
    """<p>The ID of the transit gateway policy table.</p>"""
    transit_gateway_id: NotRequired[
        "capo_ec2.types.transit_gateway_id.TransitGatewayId"
    ]
    """<p>The ID of the transit gateway.</p>"""
    state: NotRequired[
        "capo_ec2.types.transit_gateway_policy_table_state.TransitGatewayPolicyTableState"
    ]
    """<p>The state of the transit gateway policy table</p>"""
    creation_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The timestamp when the transit gateway policy table was created.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>he key-value pairs associated with the transit gateway policy table.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayPolicyTable:
    out: TransitGatewayPolicyTable = {}  # type: ignore[typeddict-item]
    child_transit_gateway_policy_table_id = el.find("transitGatewayPolicyTableId")
    if child_transit_gateway_policy_table_id is not None:
        out["transit_gateway_policy_table_id"] = str(
            child_transit_gateway_policy_table_id.text or ""
        )
    child_transit_gateway_id = el.find("transitGatewayId")
    if child_transit_gateway_id is not None:
        out["transit_gateway_id"] = str(child_transit_gateway_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.transit_gateway_policy_table_state

        out["state"] = (
            capo_ec2.types.transit_gateway_policy_table_state._deserialize_ec2_query(
                child_state
            )
        )
    child_creation_time = el.find("creationTime")
    if child_creation_time is not None:
        import capo_ec2.types.date_time

        out["creation_time"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_creation_time
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
