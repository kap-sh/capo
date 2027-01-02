"""Generated from Smithy shape ``com.amazonaws.quicksight#ListIngestionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.ingestions
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListIngestionsResponse(TypedDict, closed=True):
    ingestions: NotRequired["capo_quicksight.types.ingestions.Ingestions"]
    """<p>A list of the ingestions.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIngestionsResponse:
    out: ListIngestionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Ingestions") is not None:
        import capo_quicksight.types.ingestions

        out["ingestions"] = capo_quicksight.types.ingestions._deserialize_json(
            data["Ingestions"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
