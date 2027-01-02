"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetCoreNetworkChangeEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.integer
    import capo_networkmanager.types.max_results
    import capo_networkmanager.types.next_token


class GetCoreNetworkChangeEventsRequest(TypedDict, closed=True):
    core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId"
    """<p>The ID of a core network.</p>"""
    policy_version_id: "capo_networkmanager.types.integer.Integer"
    """<p>The ID of the policy version.</p>"""
    max_results: NotRequired["capo_networkmanager.types.max_results.MaxResults"]
    """<p>The maximum number of results to return.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetCoreNetworkChangeEventsRequest) -> dict:
    out: dict = {}
    return out
