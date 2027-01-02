"""Generated from Smithy shape ``com.amazonaws.networkmanager#AttachmentRoutingPolicyAssociationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_id
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.constrained_string_list


class AttachmentRoutingPolicyAssociationSummary(TypedDict, closed=True):
    attachment_id: NotRequired["capo_networkmanager.types.attachment_id.AttachmentId"]
    """<p>The ID of the attachment associated with the routing policy.</p>"""
    pending_routing_policies: NotRequired[
        "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
    ]
    """<p>The list of routing policies that are pending association with the attachment.</p>"""
    associated_routing_policies: NotRequired[
        "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
    ]
    """<p>The list of routing policies currently associated with the attachment.</p>"""
    routing_policy_label: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The routing policy label associated with the attachment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AttachmentRoutingPolicyAssociationSummary:
    out: AttachmentRoutingPolicyAssociationSummary = {}  # type: ignore[typeddict-item]
    if data.get("AttachmentId") is not None:
        out["attachment_id"] = data["AttachmentId"]
    if data.get("PendingRoutingPolicies") is not None:
        import capo_networkmanager.types.constrained_string_list

        out["pending_routing_policies"] = (
            capo_networkmanager.types.constrained_string_list._deserialize_json(
                data["PendingRoutingPolicies"]
            )
        )
    if data.get("AssociatedRoutingPolicies") is not None:
        import capo_networkmanager.types.constrained_string_list

        out["associated_routing_policies"] = (
            capo_networkmanager.types.constrained_string_list._deserialize_json(
                data["AssociatedRoutingPolicies"]
            )
        )
    if data.get("RoutingPolicyLabel") is not None:
        out["routing_policy_label"] = data["RoutingPolicyLabel"]
    return out
