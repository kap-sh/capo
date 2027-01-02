"""Generated from Smithy shape ``com.amazonaws.xray#GetRetrievedTracesGraphResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.retrieval_status
    import capo_xray.types.retrieved_services_list
    import capo_xray.types.string


class GetRetrievedTracesGraphResult(TypedDict, closed=True):
    retrieval_status: NotRequired["capo_xray.types.retrieval_status.RetrievalStatus"]
    """<p> Status of the retrieval. </p>"""
    services: NotRequired[
        "capo_xray.types.retrieved_services_list.RetrievedServicesList"
    ]
    """<p> Retrieved services. </p>"""
    next_token: NotRequired["capo_xray.types.string.String"]
    """<p> Specify the pagination token returned by a previous request to retrieve the next page of indexes. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRetrievedTracesGraphResult:
    out: GetRetrievedTracesGraphResult = {}  # type: ignore[typeddict-item]
    if data.get("RetrievalStatus") is not None:
        import capo_xray.types.retrieval_status

        out["retrieval_status"] = capo_xray.types.retrieval_status._deserialize_json(
            data["RetrievalStatus"]
        )
    if data.get("Services") is not None:
        import capo_xray.types.retrieved_services_list

        out["services"] = capo_xray.types.retrieved_services_list._deserialize_json(
            data["Services"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
