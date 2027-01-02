"""Generated from Smithy shape ``com.amazonaws.omics#ListReferencesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.next_token
    import capo_omics.types.reference_filter
    import capo_omics.types.reference_store_id


class ListReferencesRequest(TypedDict, closed=True):
    reference_store_id: "capo_omics.types.reference_store_id.ReferenceStoreId"
    """<p>The references' reference store ID.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of references to return in one page of results.</p>"""
    next_token: NotRequired["capo_omics.types.next_token.NextToken"]
    """<p>Specify the pagination token from a previous request to retrieve the next page of results.</p>"""
    filter: NotRequired["capo_omics.types.reference_filter.ReferenceFilter"]
    """<p>A filter to apply to the list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListReferencesRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_omics.types.reference_filter

        out["filter"] = capo_omics.types.reference_filter._serialize_json(
            value["filter"]
        )
    return out
