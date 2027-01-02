"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayConnectPeer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.date_time
    import capo_ec2.types.tag_list
    import capo_ec2.types.transit_gateway_attachment_id
    import capo_ec2.types.transit_gateway_connect_peer_configuration
    import capo_ec2.types.transit_gateway_connect_peer_id
    import capo_ec2.types.transit_gateway_connect_peer_state


class TransitGatewayConnectPeer(TypedDict, closed=True):
    transit_gateway_attachment_id: NotRequired[
        "capo_ec2.types.transit_gateway_attachment_id.TransitGatewayAttachmentId"
    ]
    """<p>The ID of the Connect attachment.</p>"""
    transit_gateway_connect_peer_id: NotRequired[
        "capo_ec2.types.transit_gateway_connect_peer_id.TransitGatewayConnectPeerId"
    ]
    """<p>The ID of the Connect peer.</p>"""
    state: NotRequired[
        "capo_ec2.types.transit_gateway_connect_peer_state.TransitGatewayConnectPeerState"
    ]
    """<p>The state of the Connect peer.</p>"""
    creation_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The creation time.</p>"""
    connect_peer_configuration: NotRequired[
        "capo_ec2.types.transit_gateway_connect_peer_configuration.TransitGatewayConnectPeerConfiguration"
    ]
    """<p>The Connect peer details.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags for the Connect peer.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayConnectPeer:
    out: TransitGatewayConnectPeer = {}  # type: ignore[typeddict-item]
    child_transit_gateway_attachment_id = el.find("transitGatewayAttachmentId")
    if child_transit_gateway_attachment_id is not None:
        out["transit_gateway_attachment_id"] = str(
            child_transit_gateway_attachment_id.text or ""
        )
    child_transit_gateway_connect_peer_id = el.find("transitGatewayConnectPeerId")
    if child_transit_gateway_connect_peer_id is not None:
        out["transit_gateway_connect_peer_id"] = str(
            child_transit_gateway_connect_peer_id.text or ""
        )
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.transit_gateway_connect_peer_state

        out["state"] = (
            capo_ec2.types.transit_gateway_connect_peer_state._deserialize_ec2_query(
                child_state
            )
        )
    child_creation_time = el.find("creationTime")
    if child_creation_time is not None:
        import capo_ec2.types.date_time

        out["creation_time"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_creation_time
        )
    child_connect_peer_configuration = el.find("connectPeerConfiguration")
    if child_connect_peer_configuration is not None:
        import capo_ec2.types.transit_gateway_connect_peer_configuration

        out["connect_peer_configuration"] = (
            capo_ec2.types.transit_gateway_connect_peer_configuration._deserialize_ec2_query(
                child_connect_peer_configuration
            )
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
