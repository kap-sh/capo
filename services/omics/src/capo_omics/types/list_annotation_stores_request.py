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
def serialize_json(value: ListAnnotationStoresRequest) -> dict:
    out: dict = {}
    if "ids" in value:
        import capo_omics.types.id_list

        out["ids"] = capo_omics.types.id_list.serialize_json(value["ids"])
    if "filter" in value:
        import capo_omics.types.list_annotation_stores_filter

        out["filter"] = capo_omics.types.list_annotation_stores_filter.serialize_json(
            value["filter"]
        )
    return out


def deserialize_json(data: dict) -> ListAnnotationStoresRequest:
    out: ListAnnotationStoresRequest = {}  # type: ignore[typeddict-item]
    if data.get("ids") is not None:
        import capo_omics.types.id_list

        out["ids"] = capo_omics.types.id_list.deserialize_json(data["ids"])
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("filter") is not None:
        import capo_omics.types.list_annotation_stores_filter

        out["filter"] = capo_omics.types.list_annotation_stores_filter.deserialize_json(
            data["filter"]
        )
    return out
