"""Generated from Smithy shape ``com.amazonaws.appflow#ListFlowsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.max_results
    import capo_appflow.types.next_token


class ListFlowsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_appflow.types.max_results.MaxResults"]
    """<p> Specifies the maximum number of items that should be returned in the result set. </p>"""
    next_token: NotRequired["capo_appflow.types.next_token.NextToken"]
    """<p> The pagination token for next page of data. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListFlowsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
