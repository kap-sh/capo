"""Generated from Smithy shape ``com.amazonaws.networkmanager#LinkAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.device_id
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.link_association_state
    import capo_networkmanager.types.link_id


class LinkAssociation(TypedDict, closed=True):
    global_network_id: NotRequired[
        "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    ]
    """<p>The ID of the global network.</p>"""
    device_id: NotRequired["capo_networkmanager.types.device_id.DeviceId"]
    """<p>The device ID for the link association.</p>"""
    link_id: NotRequired["capo_networkmanager.types.link_id.LinkId"]
    """<p>The ID of the link.</p>"""
    link_association_state: NotRequired[
        "capo_networkmanager.types.link_association_state.LinkAssociationState"
    ]
    """<p>The state of the association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LinkAssociation:
    out: LinkAssociation = {}  # type: ignore[typeddict-item]
    if data.get("GlobalNetworkId") is not None:
        out["global_network_id"] = data["GlobalNetworkId"]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    if data.get("LinkId") is not None:
        out["link_id"] = data["LinkId"]
    if data.get("LinkAssociationState") is not None:
        import capo_networkmanager.types.link_association_state

        out["link_association_state"] = (
            capo_networkmanager.types.link_association_state._deserialize_json(
                data["LinkAssociationState"]
            )
        )
    return out
