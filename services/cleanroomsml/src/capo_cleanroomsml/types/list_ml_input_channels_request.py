"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#ListMLInputChannelsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.max_results
    import capo_cleanroomsml.types.next_token
    import capo_cleanroomsml.types.uuid


class ListMLInputChannelsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_cleanroomsml.types.next_token.NextToken"]
    """<p>The token value retrieved from a previous call to access the next page of results.</p>"""
    max_results: NotRequired["capo_cleanroomsml.types.max_results.MaxResults"]
    """<p>The maximum number of ML input channels to return.</p>"""
    membership_identifier: "capo_cleanroomsml.types.uuid.UUID"
    """<p>The membership ID of the membership that contains the ML input channels that you want to list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListMLInputChannelsRequest) -> dict:
    out: dict = {}
    return out
