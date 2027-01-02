"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectPeerSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_id
    import capo_networkmanager.types.connect_peer_id
    import capo_networkmanager.types.connect_peer_state
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.date_time
    import capo_networkmanager.types.external_region_code
    import capo_networkmanager.types.subnet_arn
    import capo_networkmanager.types.tag_list


class ConnectPeerSummary(TypedDict, closed=True):
    core_network_id: NotRequired[
        "capo_networkmanager.types.core_network_id.CoreNetworkId"
    ]
    """<p>The ID of a core network.</p>"""
    connect_attachment_id: NotRequired[
        "capo_networkmanager.types.attachment_id.AttachmentId"
    ]
    """<p>The ID of a Connect peer attachment.</p>"""
    connect_peer_id: NotRequired[
        "capo_networkmanager.types.connect_peer_id.ConnectPeerId"
    ]
    """<p>The ID of a Connect peer.</p>"""
    edge_location: NotRequired[
        "capo_networkmanager.types.external_region_code.ExternalRegionCode"
    ]
    """<p>The Region where the edge is located.</p>"""
    connect_peer_state: NotRequired[
        "capo_networkmanager.types.connect_peer_state.ConnectPeerState"
    ]
    """<p>The state of a Connect peer.</p>"""
    created_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The timestamp when a Connect peer was created.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The list of key-value tags associated with the Connect peer summary.</p>"""
    subnet_arn: NotRequired["capo_networkmanager.types.subnet_arn.SubnetArn"]
    """<p>The subnet ARN for the Connect peer summary.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectPeerSummary:
    out: ConnectPeerSummary = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    if data.get("ConnectAttachmentId") is not None:
        out["connect_attachment_id"] = data["ConnectAttachmentId"]
    if data.get("ConnectPeerId") is not None:
        out["connect_peer_id"] = data["ConnectPeerId"]
    if data.get("EdgeLocation") is not None:
        out["edge_location"] = data["EdgeLocation"]
    if data.get("ConnectPeerState") is not None:
        import capo_networkmanager.types.connect_peer_state

        out["connect_peer_state"] = (
            capo_networkmanager.types.connect_peer_state._deserialize_json(
                data["ConnectPeerState"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_networkmanager.types.date_time

        out["created_at"] = capo_networkmanager.types.date_time._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list._deserialize_json(data["Tags"])
    if data.get("SubnetArn") is not None:
        out["subnet_arn"] = data["SubnetArn"]
    return out
