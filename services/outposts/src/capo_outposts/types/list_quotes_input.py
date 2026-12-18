"""Generated from Smithy shape ``com.amazonaws.outposts#ListQuotesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.max_results1000
    import capo_outposts.types.token


class ListQuotesInput(TypedDict, closed=True):
    next_token: NotRequired["capo_outposts.types.token.Token"]
    """<p>The pagination token.</p>"""
    max_results: NotRequired["capo_outposts.types.max_results1000.MaxResults1000"]
    """<p>The maximum page size.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListQuotesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListQuotesInput:
    out: ListQuotesInput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
