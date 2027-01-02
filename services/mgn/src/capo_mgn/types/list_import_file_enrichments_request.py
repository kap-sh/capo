"""Generated from Smithy shape ``com.amazonaws.mgn#ListImportFileEnrichmentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.list_import_file_enrichments_filters
    import capo_mgn.types.max_results_type
    import capo_mgn.types.pagination_token


class ListImportFileEnrichmentsRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_mgn.types.list_import_file_enrichments_filters.ListImportFileEnrichmentsFilters"
    ]
    """<p>Filters to apply when listing import file enrichment jobs.</p>"""
    max_results: NotRequired["capo_mgn.types.max_results_type.MaxResultsType"]
    """<p>The maximum number of results to return in a single call.</p>"""
    next_token: NotRequired["capo_mgn.types.pagination_token.PaginationToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListImportFileEnrichmentsRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_mgn.types.list_import_file_enrichments_filters

        out["filters"] = (
            capo_mgn.types.list_import_file_enrichments_filters._serialize_json(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
