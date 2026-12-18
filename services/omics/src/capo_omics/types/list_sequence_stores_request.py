"""Generated from Smithy shape ``com.amazonaws.omics#ListSequenceStoresRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.next_token
    import capo_omics.types.sequence_store_filter


class ListSequenceStoresRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of stores to return in one page of results.</p>"""
    next_token: NotRequired["capo_omics.types.next_token.NextToken"]
    """<p>Specify the pagination token from a previous request to retrieve the next page of results.</p>"""
    filter: NotRequired["capo_omics.types.sequence_store_filter.SequenceStoreFilter"]
    """<p>A filter to apply to the list.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSequenceStoresRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_omics.types.sequence_store_filter

        out["filter"] = capo_omics.types.sequence_store_filter.serialize_json(
            value["filter"]
        )
    return out


def deserialize_json(data: dict) -> ListSequenceStoresRequest:
    out: ListSequenceStoresRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("filter") is not None:
        import capo_omics.types.sequence_store_filter

        out["filter"] = capo_omics.types.sequence_store_filter.deserialize_json(
            data["filter"]
        )
    return out
