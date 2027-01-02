"""Generated from Smithy shape ``com.amazonaws.continuum#ListIntegrationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.max_results
    import capo_continuum.types.next_token


class ListIntegrationsInput(TypedDict, closed=True):
    max_results: NotRequired["capo_continuum.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single call. Must be between 1 and 100.</p>"""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """<p>A pagination token returned by a previous call, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListIntegrationsInput) -> dict:
    out: dict = {}
    return out
