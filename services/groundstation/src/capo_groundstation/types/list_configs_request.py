"""Generated from Smithy shape ``com.amazonaws.groundstation#ListConfigsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.pagination_max_results
    import capo_groundstation.types.pagination_token


class ListConfigsRequest(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_groundstation.types.pagination_max_results.PaginationMaxResults"
    ]
    """<p>Maximum number of <code>Configs</code> returned.</p>"""
    next_token: NotRequired["capo_groundstation.types.pagination_token.PaginationToken"]
    """<p>Next token returned in the request of a previous <code>ListConfigs</code> call. Used to get the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListConfigsRequest) -> dict:
    out: dict = {}
    return out
