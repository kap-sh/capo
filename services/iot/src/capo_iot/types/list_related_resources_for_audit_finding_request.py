"""Generated from Smithy shape ``com.amazonaws.iot#ListRelatedResourcesForAuditFindingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.finding_id
    import capo_iot.types.max_results
    import capo_iot.types.next_token


class ListRelatedResourcesForAuditFindingRequest(TypedDict, closed=True):
    finding_id: "capo_iot.types.finding_id.FindingId"
    """<p>The finding Id.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results.</p>"""
    max_results: NotRequired["capo_iot.types.max_results.MaxResults"]
    """<p>The maximum number of results to return at one time.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListRelatedResourcesForAuditFindingRequest) -> dict:
    out: dict = {}
    return out
