"""Generated from Smithy shape ``com.amazonaws.osis#ListPipelineEndpointsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.max_results
    import capo_osis.types.next_token


class ListPipelineEndpointsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_osis.types.max_results.MaxResults"]
    """<p>The maximum number of pipeline endpoints to return in the response.</p>"""
    next_token: NotRequired["capo_osis.types.next_token.NextToken"]
    """<p>If your initial <code>ListPipelineEndpoints</code> operation returns a <code>NextToken</code>, you can include the returned <code>NextToken</code> in subsequent <code>ListPipelineEndpoints</code> operations, which returns results in the next page.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListPipelineEndpointsRequest) -> dict:
    out: dict = {}
    return out
