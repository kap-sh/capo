"""Generated from Smithy shape ``com.amazonaws.mgn#ListImportFileEnrichmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.import_file_enrichments_list
    import capo_mgn.types.pagination_token


class ListImportFileEnrichmentsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_mgn.types.import_file_enrichments_list.ImportFileEnrichmentsList"
    ]
    """<p>A list of import file enrichment jobs.</p>"""
    next_token: NotRequired["capo_mgn.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListImportFileEnrichmentsResponse:
    out: ListImportFileEnrichmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_mgn.types.import_file_enrichments_list

        out["items"] = capo_mgn.types.import_file_enrichments_list._deserialize_json(
            data["items"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
