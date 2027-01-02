"""Generated from Smithy shape ``com.amazonaws.detective#ListInvitationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.member_results_limit
    import capo_detective.types.pagination_token


class ListInvitationsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_detective.types.pagination_token.PaginationToken"]
    """<p>For requests to retrieve the next page of results, the pagination token that was returned with the previous page of results. The initial request does not include a pagination token.</p>"""
    max_results: NotRequired[
        "capo_detective.types.member_results_limit.MemberResultsLimit"
    ]
    """<p>The maximum number of behavior graph invitations to return in the response. The total must be less than the overall limit on the number of results to return, which is currently 200.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListInvitationsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
