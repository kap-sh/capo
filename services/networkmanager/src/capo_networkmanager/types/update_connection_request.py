"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connection_id
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.link_id


class UpdateConnectionRequest(TypedDict, closed=True):
    global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    """<p>The ID of the global network.</p>"""
    connection_id: "capo_networkmanager.types.connection_id.ConnectionId"
    """<p>The ID of the connection.</p>"""
    link_id: NotRequired["capo_networkmanager.types.link_id.LinkId"]
    """<p>The ID of the link for the first device in the connection.</p>"""
    connected_link_id: NotRequired["capo_networkmanager.types.link_id.LinkId"]
    """<p>The ID of the link for the second device in the connection.</p>"""
    description: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>A description of the connection.</p> <p>Length Constraints: Maximum length of 256 characters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateConnectionRequest) -> dict:
    out: dict = {}
    if "link_id" in value:
        out["LinkId"] = value["link_id"]
    if "connected_link_id" in value:
        out["ConnectedLinkId"] = value["connected_link_id"]
    if "description" in value:
        out["Description"] = value["description"]
    return out
