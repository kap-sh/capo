"""Generated from Smithy shape ``com.amazonaws.detective#ListOrganizationAdminAccountsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.member_results_limit
    import capo_detective.types.pagination_token


class ListOrganizationAdminAccountsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_detective.types.pagination_token.PaginationToken"]
    """<p>For requests to get the next page of results, the pagination token that was returned with the previous set of results. The initial request does not include a pagination token.</p>"""
    max_results: NotRequired[
        "capo_detective.types.member_results_limit.MemberResultsLimit"
    ]
    """<p>The maximum number of results to return.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListOrganizationAdminAccountsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
