"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectPeer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_id
    import capo_networkmanager.types.connect_peer_configuration
    import capo_networkmanager.types.connect_peer_error_list
    import capo_networkmanager.types.connect_peer_id
    import capo_networkmanager.types.connect_peer_state
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.date_time
    import capo_networkmanager.types.external_region_code
    import capo_networkmanager.types.subnet_arn
    import capo_networkmanager.types.tag_list


class ConnectPeer(TypedDict, closed=True):
    core_network_id: NotRequired[
        "capo_networkmanager.types.core_network_id.CoreNetworkId"
    ]
    """<p>The ID of a core network.</p>"""
    connect_attachment_id: NotRequired[
        "capo_networkmanager.types.attachment_id.AttachmentId"
    ]
    """<p>The ID of the attachment to connect.</p>"""
    connect_peer_id: NotRequired[
        "capo_networkmanager.types.connect_peer_id.ConnectPeerId"
    ]
    """<p>The ID of the Connect peer.</p>"""
    edge_location: NotRequired[
        "capo_networkmanager.types.external_region_code.ExternalRegionCode"
    ]
    """<p>The Connect peer Regions where edges are located.</p>"""
    state: NotRequired["capo_networkmanager.types.connect_peer_state.ConnectPeerState"]
    """<p>The state of the Connect peer.</p>"""
    created_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The timestamp when the Connect peer was created.</p>"""
    configuration: NotRequired[
        "capo_networkmanager.types.connect_peer_configuration.ConnectPeerConfiguration"
    ]
    """<p>The configuration of the Connect peer.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The list of key-value tags associated with the Connect peer.</p>"""
    subnet_arn: NotRequired["capo_networkmanager.types.subnet_arn.SubnetArn"]
    """<p>The subnet ARN for the Connect peer. This only applies only when the protocol is NO_ENCAP.</p>"""
    last_modification_errors: NotRequired[
        "capo_networkmanager.types.connect_peer_error_list.ConnectPeerErrorList"
    ]
    """<p>Describes the error associated with the attachment request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectPeer:
    out: ConnectPeer = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    if data.get("ConnectAttachmentId") is not None:
        out["connect_attachment_id"] = data["ConnectAttachmentId"]
    if data.get("ConnectPeerId") is not None:
        out["connect_peer_id"] = data["ConnectPeerId"]
    if data.get("EdgeLocation") is not None:
        out["edge_location"] = data["EdgeLocation"]
    if data.get("State") is not None:
        import capo_networkmanager.types.connect_peer_state

        out["state"] = capo_networkmanager.types.connect_peer_state._deserialize_json(
            data["State"]
        )
    if data.get("CreatedAt") is not None:
        import capo_networkmanager.types.date_time

        out["created_at"] = capo_networkmanager.types.date_time._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("Configuration") is not None:
        import capo_networkmanager.types.connect_peer_configuration

        out["configuration"] = (
            capo_networkmanager.types.connect_peer_configuration._deserialize_json(
                data["Configuration"]
            )
        )
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list._deserialize_json(data["Tags"])
    if data.get("SubnetArn") is not None:
        out["subnet_arn"] = data["SubnetArn"]
    if data.get("LastModificationErrors") is not None:
        import capo_networkmanager.types.connect_peer_error_list

        out["last_modification_errors"] = (
            capo_networkmanager.types.connect_peer_error_list._deserialize_json(
                data["LastModificationErrors"]
            )
        )
    return out
