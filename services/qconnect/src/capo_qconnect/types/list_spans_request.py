"""Generated from Smithy shape ``com.amazonaws.qconnect#ListSpansRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.max_results
    import capo_qconnect.types.next_token
    import capo_qconnect.types.uuid_or_arn


class ListSpansRequest(TypedDict, closed=True):
    assistant_id: "capo_qconnect.types.uuid_or_arn.UuidOrArn"
    """<p>UUID or ARN of the Connect AI Assistant resource</p>"""
    session_id: "capo_qconnect.types.uuid_or_arn.UuidOrArn"
    """<p>UUID or ARN of the Connect AI Session resource</p>"""
    next_token: NotRequired["capo_qconnect.types.next_token.NextToken"]
    """<p>Pagination token for retrieving the next page of results</p>"""
    max_results: NotRequired["capo_qconnect.types.max_results.MaxResults"]
    """<p>Maximum number of spans to return per page</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSpansRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSpansRequest:
    out: ListSpansRequest = {}  # type: ignore[typeddict-item]
    if data.get("assistantId") is not None:
        out["assistant_id"] = data["assistantId"]
    else:
        out["assistant_id"] = ""
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    else:
        out["session_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
