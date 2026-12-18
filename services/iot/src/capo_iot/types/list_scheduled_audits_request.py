"""Generated from Smithy shape ``com.amazonaws.iot#ListScheduledAuditsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.max_results
    import capo_iot.types.next_token


class ListScheduledAuditsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token for the next set of results.</p>"""
    max_results: NotRequired["capo_iot.types.max_results.MaxResults"]
    """<p>The maximum number of results to return at one time. The default is 25.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListScheduledAuditsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListScheduledAuditsRequest:
    out: ListScheduledAuditsRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
