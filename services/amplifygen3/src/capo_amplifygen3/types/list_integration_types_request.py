"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListIntegrationTypesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.next_token


class ListIntegrationTypesRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_amplifygen3.types.max_results.MaxResults"]
    """<p>The maximum number of integration types to return in one page.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>A pagination token returned from a previous request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListIntegrationTypesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListIntegrationTypesRequest:
    out: ListIntegrationTypesRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
