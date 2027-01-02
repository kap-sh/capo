"""Generated from Smithy shape ``com.amazonaws.networkmanager#Connection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connection_arn
    import capo_networkmanager.types.connection_id
    import capo_networkmanager.types.connection_state
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.date_time
    import capo_networkmanager.types.device_id
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.link_id
    import capo_networkmanager.types.tag_list


class Connection(TypedDict, closed=True):
    connection_id: NotRequired["capo_networkmanager.types.connection_id.ConnectionId"]
    """<p>The ID of the connection.</p>"""
    connection_arn: NotRequired[
        "capo_networkmanager.types.connection_arn.ConnectionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the connection.</p>"""
    global_network_id: NotRequired[
        "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    ]
    """<p>The ID of the global network.</p>"""
    device_id: NotRequired["capo_networkmanager.types.device_id.DeviceId"]
    """<p>The ID of the first device in the connection.</p>"""
    connected_device_id: NotRequired["capo_networkmanager.types.device_id.DeviceId"]
    """<p>The ID of the second device in the connection.</p>"""
    link_id: NotRequired["capo_networkmanager.types.link_id.LinkId"]
    """<p>The ID of the link for the first device in the connection.</p>"""
    connected_link_id: NotRequired["capo_networkmanager.types.link_id.LinkId"]
    """<p>The ID of the link for the second device in the connection.</p>"""
    description: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The description of the connection.</p>"""
    created_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The date and time that the connection was created.</p>"""
    state: NotRequired["capo_networkmanager.types.connection_state.ConnectionState"]
    """<p>The state of the connection.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The tags for the connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Connection:
    out: Connection = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionId") is not None:
        out["connection_id"] = data["ConnectionId"]
    if data.get("ConnectionArn") is not None:
        out["connection_arn"] = data["ConnectionArn"]
    if data.get("GlobalNetworkId") is not None:
        out["global_network_id"] = data["GlobalNetworkId"]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    if data.get("ConnectedDeviceId") is not None:
        out["connected_device_id"] = data["ConnectedDeviceId"]
    if data.get("LinkId") is not None:
        out["link_id"] = data["LinkId"]
    if data.get("ConnectedLinkId") is not None:
        out["connected_link_id"] = data["ConnectedLinkId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedAt") is not None:
        import capo_networkmanager.types.date_time

        out["created_at"] = capo_networkmanager.types.date_time._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("State") is not None:
        import capo_networkmanager.types.connection_state

        out["state"] = capo_networkmanager.types.connection_state._deserialize_json(
            data["State"]
        )
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list._deserialize_json(data["Tags"])
    return out
