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
def _serialize_json(value: ListTargetDomainsInput) -> dict:
    out: dict = {}
    return out
