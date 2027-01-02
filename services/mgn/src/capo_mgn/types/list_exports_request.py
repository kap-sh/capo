"""Generated from Smithy shape ``com.amazonaws.mgn#ListExportsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.list_exports_request_filters
    import capo_mgn.types.max_results_type
    import capo_mgn.types.pagination_token


class ListExportsRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_mgn.types.list_exports_request_filters.ListExportsRequestFilters"
    ]
    max_results: NotRequired["capo_mgn.types.max_results_type.MaxResultsType"]
    """<p>List export request max results.</p>"""
    next_token: NotRequired["capo_mgn.types.pagination_token.PaginationToken"]
    """<p>List export request next token.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListExportsRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_mgn.types.list_exports_request_filters

        out["filters"] = capo_mgn.types.list_exports_request_filters._serialize_json(
            value["filters"]
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
