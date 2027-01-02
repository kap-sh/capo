"""Generated from Smithy shape ``com.amazonaws.mgn#ListWavesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id
    import capo_mgn.types.list_waves_request_filters
    import capo_mgn.types.max_results_type
    import capo_mgn.types.pagination_token


class ListWavesRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_mgn.types.list_waves_request_filters.ListWavesRequestFilters"
    ]
    """<p>Waves list filters.</p>"""
    max_results: NotRequired["capo_mgn.types.max_results_type.MaxResultsType"]
    """<p>Maximum results to return when listing waves.</p>"""
    next_token: NotRequired["capo_mgn.types.pagination_token.PaginationToken"]
    """<p>Request next token.</p>"""
    account_id: NotRequired["capo_mgn.types.account_id.AccountID"]
    """<p>Request account ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListWavesRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_mgn.types.list_waves_request_filters

        out["filters"] = capo_mgn.types.list_waves_request_filters._serialize_json(
            value["filters"]
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "account_id" in value:
        out["accountID"] = value["account_id"]
    return out
