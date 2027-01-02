"""Generated from Smithy shape ``com.amazonaws.xray#GetRetrievedTracesGraphRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.retrieval_token
    import capo_xray.types.string


class GetRetrievedTracesGraphRequest(TypedDict, closed=True):
    retrieval_token: "capo_xray.types.retrieval_token.RetrievalToken"
    """<p> Retrieval token. </p>"""
    next_token: NotRequired["capo_xray.types.string.String"]
    """<p> Specify the pagination token returned by a previous request to retrieve the next page of indexes. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetRetrievedTracesGraphRequest) -> dict:
    out: dict = {}
    out["RetrievalToken"] = value["retrieval_token"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
