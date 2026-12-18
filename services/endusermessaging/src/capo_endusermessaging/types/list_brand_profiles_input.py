"""Generated from Smithy shape ``com.amazonaws.endusermessaging#ListBrandProfilesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.max_results
    import capo_endusermessaging.types.next_token


class ListBrandProfilesInput(TypedDict, closed=True):
    next_token: NotRequired["capo_endusermessaging.types.next_token.NextToken"]
    """<p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>"""
    max_results: NotRequired["capo_endusermessaging.types.max_results.MaxResults"]
    """<p>The maximum number of results to return per page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListBrandProfilesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListBrandProfilesInput:
    out: ListBrandProfilesInput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
