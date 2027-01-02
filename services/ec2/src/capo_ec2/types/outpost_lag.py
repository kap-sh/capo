"""Generated from Smithy shape ``com.amazonaws.ec2#OutpostLag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway_virtual_interface_id_set
    import capo_ec2.types.outpost_lag_id
    import capo_ec2.types.service_link_virtual_interface_id_set
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class OutpostLag(TypedDict, closed=True):
    outpost_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Number (ARN) of the Outpost LAG.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Outpost LAG owner.</p>"""
    state: NotRequired["capo_ec2.types.string.String"]
    """<p>The current state of the Outpost LAG.</p>"""
    outpost_lag_id: NotRequired["capo_ec2.types.outpost_lag_id.OutpostLagId"]
    """<p>The ID of the Outpost LAG.</p>"""
    local_gateway_virtual_interface_ids: NotRequired[
        "capo_ec2.types.local_gateway_virtual_interface_id_set.LocalGatewayVirtualInterfaceIdSet"
    ]
    """<p>The IDs of the local gateway virtual interfaces associated with the Outpost LAG.</p>"""
    service_link_virtual_interface_ids: NotRequired[
        "capo_ec2.types.service_link_virtual_interface_id_set.ServiceLinkVirtualInterfaceIdSet"
    ]
    """<p>The service link virtual interface IDs associated with the Outpost LAG.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags associated with the Outpost LAG.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> OutpostLag:
    out: OutpostLag = {}  # type: ignore[typeddict-item]
    child_outpost_arn = el.find("outpostArn")
    if child_outpost_arn is not None:
        out["outpost_arn"] = str(child_outpost_arn.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        out["state"] = str(child_state.text or "")
    child_outpost_lag_id = el.find("outpostLagId")
    if child_outpost_lag_id is not None:
        out["outpost_lag_id"] = str(child_outpost_lag_id.text or "")
    child_local_gateway_virtual_interface_ids = el.find(
        "localGatewayVirtualInterfaceIdSet"
    )
    if child_local_gateway_virtual_interface_ids is not None:
        import capo_ec2.types.local_gateway_virtual_interface_id_set

        out["local_gateway_virtual_interface_ids"] = (
            capo_ec2.types.local_gateway_virtual_interface_id_set._deserialize_ec2_query(
                child_local_gateway_virtual_interface_ids
            )
        )
    child_service_link_virtual_interface_ids = el.find(
        "serviceLinkVirtualInterfaceIdSet"
    )
    if child_service_link_virtual_interface_ids is not None:
        import capo_ec2.types.service_link_virtual_interface_id_set

        out["service_link_virtual_interface_ids"] = (
            capo_ec2.types.service_link_virtual_interface_id_set._deserialize_ec2_query(
                child_service_link_virtual_interface_ids
            )
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
