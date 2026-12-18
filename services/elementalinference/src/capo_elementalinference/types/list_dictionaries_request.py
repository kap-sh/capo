"""Generated from Smithy shape ``com.amazonaws.elementalinference#ListDictionariesRequest``."""

from typing_extensions import NotRequired, TypedDict


class ListDictionariesRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return per API request. Valid range: 1 to 100.</p>"""
    next_token: NotRequired["str"]
    """<p>The token that identifies the next batch of results to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDictionariesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDictionariesRequest:
    out: ListDictionariesRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
