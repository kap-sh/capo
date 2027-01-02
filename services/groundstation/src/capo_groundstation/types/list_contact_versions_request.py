"""Generated from Smithy shape ``com.amazonaws.groundstation#ListContactVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.pagination_max_results
    import capo_groundstation.types.pagination_token
    import capo_groundstation.types.uuid


class ListContactVersionsRequest(TypedDict, closed=True):
    contact_id: "capo_groundstation.types.uuid.Uuid"
    """<p>UUID of a contact.</p>"""
    max_results: NotRequired[
        "capo_groundstation.types.pagination_max_results.PaginationMaxResults"
    ]
    """<p>Maximum number of contact versions returned.</p>"""
    next_token: NotRequired["capo_groundstation.types.pagination_token.PaginationToken"]
    """<p>Next token returned in the request of a previous <code>ListContactVersions</code> call. Used to get the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListContactVersionsRequest) -> dict:
    out: dict = {}
    return out
