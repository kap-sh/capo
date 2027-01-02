"""Generated from Smithy shape ``com.amazonaws.oam#ListSinksInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_oam.types.list_sinks_max_results
    import capo_oam.types.next_token


class ListSinksInput(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_oam.types.list_sinks_max_results.ListSinksMaxResults"
    ]
    """<p>Limits the number of returned links to the specified number.</p>"""
    next_token: NotRequired["capo_oam.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. You received this token from a previous call.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListSinksInput) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
