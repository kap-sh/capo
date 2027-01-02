"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListAttachmentRoutingPolicyAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_id
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.max_results
    import capo_networkmanager.types.next_token


class ListAttachmentRoutingPolicyAssociationsRequest(TypedDict, closed=True):
    core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId"
    """<p>The ID of the core network to list attachment routing policy associations for.</p>"""
    attachment_id: NotRequired["capo_networkmanager.types.attachment_id.AttachmentId"]
    """<p>The ID of a specific attachment to filter the routing policy associations.</p>"""
    max_results: NotRequired["capo_networkmanager.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single page.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListAttachmentRoutingPolicyAssociationsRequest) -> dict:
    out: dict = {}
    return out
