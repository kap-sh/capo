"""Generated from Smithy shape ``com.amazonaws.networkmanager#RemoveAttachmentRoutingPolicyLabelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_id
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.core_network_id


class RemoveAttachmentRoutingPolicyLabelResponse(TypedDict, closed=True):
    core_network_id: NotRequired[
        "capo_networkmanager.types.core_network_id.CoreNetworkId"
    ]
    """<p>The ID of the core network containing the attachment.</p>"""
    attachment_id: NotRequired["capo_networkmanager.types.attachment_id.AttachmentId"]
    """<p>The ID of the attachment from which the routing policy label was removed.</p>"""
    routing_policy_label: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The routing policy label that was removed from the attachment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemoveAttachmentRoutingPolicyLabelResponse:
    out: RemoveAttachmentRoutingPolicyLabelResponse = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    if data.get("AttachmentId") is not None:
        out["attachment_id"] = data["AttachmentId"]
    if data.get("RoutingPolicyLabel") is not None:
        out["routing_policy_label"] = data["RoutingPolicyLabel"]
    return out
