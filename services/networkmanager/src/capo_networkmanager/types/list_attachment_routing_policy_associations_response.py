"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListAttachmentRoutingPolicyAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_routing_policy_associations_list
    import capo_networkmanager.types.next_token


class ListAttachmentRoutingPolicyAssociationsResponse(TypedDict, closed=True):
    attachment_routing_policy_associations: NotRequired[
        "capo_networkmanager.types.attachment_routing_policy_associations_list.AttachmentRoutingPolicyAssociationsList"
    ]
    """<p>The list of attachment routing policy associations.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAttachmentRoutingPolicyAssociationsResponse:
    out: ListAttachmentRoutingPolicyAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AttachmentRoutingPolicyAssociations") is not None:
        import capo_networkmanager.types.attachment_routing_policy_associations_list

        out["attachment_routing_policy_associations"] = (
            capo_networkmanager.types.attachment_routing_policy_associations_list._deserialize_json(
                data["AttachmentRoutingPolicyAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
