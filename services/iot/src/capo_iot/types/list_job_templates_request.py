"""Generated from Smithy shape ``com.amazonaws.iot#ListJobTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.laser_max_results
    import capo_iot.types.next_token


class ListJobTemplatesRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_iot.types.laser_max_results.LaserMaxResults"]
    """<p>The maximum number of results to return in the list.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token to use to return the next set of results in the list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListJobTemplatesRequest) -> dict:
    out: dict = {}
    return out
