"""Generated from Smithy shape ``com.amazonaws.omics#ListAnnotationStoresRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.id_list
    import capo_omics.types.list_annotation_stores_filter


class ListAnnotationStoresRequest(TypedDict, closed=True):
    ids: NotRequired["capo_omics.types.id_list.IdList"]
    """<p>IDs of stores to list.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of stores to return in one page of results.</p>"""
    next_token: NotRequired["str"]
    """<p>Specify the pagination token from a previous request to retrieve the next page of results.</p>"""
    filter: NotRequired[
        "capo_omics.types.list_annotation_stores_filter.ListAnnotationStoresFilter"
    ]
    """<p>A filter to apply to the list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListAnnotationStoresRequest) -> dict:
    out: dict = {}
    if "ids" in value:
        import capo_omics.types.id_list

        out["ids"] = capo_omics.types.id_list._serialize_json(value["ids"])
    if "filter" in value:
        import capo_omics.types.list_annotation_stores_filter

        out["filter"] = capo_omics.types.list_annotation_stores_filter._serialize_json(
            value["filter"]
        )
    return out
