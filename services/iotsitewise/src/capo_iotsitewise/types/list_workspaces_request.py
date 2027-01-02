"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ListWorkspacesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.max_results
    import capo_iotsitewise.types.next_token


class ListWorkspacesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_iotsitewise.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results.</p>"""
    max_results: NotRequired["capo_iotsitewise.types.max_results.MaxResults"]
    """<p>The maximum number of results to return for each paginated request. Default: 50.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListWorkspacesRequest) -> dict:
    out: dict = {}
    return out
