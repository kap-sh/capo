"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGateway``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.date_time
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.transit_gateway_options
    import capo_ec2.types.transit_gateway_state


class TransitGateway(TypedDict, closed=True):
    transit_gateway_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the transit gateway.</p>"""
    transit_gateway_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the transit gateway.</p>"""
    state: NotRequired["capo_ec2.types.transit_gateway_state.TransitGatewayState"]
    """<p>The state of the transit gateway.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the transit gateway.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description of the transit gateway.</p>"""
    creation_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The creation time.</p>"""
    options: NotRequired["capo_ec2.types.transit_gateway_options.TransitGatewayOptions"]
    """<p>The transit gateway options.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags for the transit gateway.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGateway:
    out: TransitGateway = {}  # type: ignore[typeddict-item]
    child_transit_gateway_id = el.find("transitGatewayId")
    if child_transit_gateway_id is not None:
        out["transit_gateway_id"] = str(child_transit_gateway_id.text or "")
    child_transit_gateway_arn = el.find("transitGatewayArn")
    if child_transit_gateway_arn is not None:
        out["transit_gateway_arn"] = str(child_transit_gateway_arn.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.transit_gateway_state

        out["state"] = capo_ec2.types.transit_gateway_state._deserialize_ec2_query(
            child_state
        )
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_creation_time = el.find("creationTime")
    if child_creation_time is not None:
        import capo_ec2.types.date_time

        out["creation_time"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_creation_time
        )
    child_options = el.find("options")
    if child_options is not None:
        import capo_ec2.types.transit_gateway_options

        out["options"] = capo_ec2.types.transit_gateway_options._deserialize_ec2_query(
            child_options
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
