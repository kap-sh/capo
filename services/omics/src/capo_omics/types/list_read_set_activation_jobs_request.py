"""Generated from Smithy shape ``com.amazonaws.omics#ListReadSetActivationJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.activate_read_set_filter
    import capo_omics.types.next_token
    import capo_omics.types.sequence_store_id


class ListReadSetActivationJobsRequest(TypedDict, closed=True):
    sequence_store_id: "capo_omics.types.sequence_store_id.SequenceStoreId"
    """<p>The read set's sequence store ID.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of read set activation jobs to return in one page of results.</p>"""
    next_token: NotRequired["capo_omics.types.next_token.NextToken"]
    """<p>Specify the pagination token from a previous request to retrieve the next page of results.</p>"""
    filter: NotRequired[
        "capo_omics.types.activate_read_set_filter.ActivateReadSetFilter"
    ]
    """<p>A filter to apply to the list.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListReadSetActivationJobsRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_omics.types.activate_read_set_filter

        out["filter"] = capo_omics.types.activate_read_set_filter.serialize_json(
            value["filter"]
        )
    return out


def deserialize_json(data: dict) -> ListReadSetActivationJobsRequest:
    out: ListReadSetActivationJobsRequest = {}  # type: ignore[typeddict-item]
    if data.get("sequenceStoreId") is not None:
        out["sequence_store_id"] = data["sequenceStoreId"]
    else:
        out["sequence_store_id"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("filter") is not None:
        import capo_omics.types.activate_read_set_filter

        out["filter"] = capo_omics.types.activate_read_set_filter.deserialize_json(
            data["filter"]
        )
    return out
