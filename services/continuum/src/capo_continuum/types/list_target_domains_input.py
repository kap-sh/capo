"""Generated from Smithy shape ``com.amazonaws.continuum#ListTargetDomainsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.max_results
    import capo_continuum.types.next_token


class ListTargetDomainsInput(TypedDict, closed=True):
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """<p>Token for pagination.</p>"""
    max_results: NotRequired["capo_continuum.types.max_results.MaxResults"]
    """<p>Maximum number of target domains to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTargetDomainsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTargetDomainsInput:
    out: ListTargetDomainsInput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
