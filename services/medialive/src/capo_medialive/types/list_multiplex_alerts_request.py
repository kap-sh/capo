"""Generated from Smithy shape ``com.amazonaws.medialive#ListMultiplexAlertsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.max_results


class ListMultiplexAlertsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_medialive.types.max_results.MaxResults"]
    """The maximum number of items to return"""
    multiplex_id: "capo_medialive.types.__string.__string"
    """The unique ID of the multiplex"""
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """The next pagination token"""
    state_filter: NotRequired["capo_medialive.types.__string.__string"]
    """Specifies the set of alerts to return based on their state. SET - Return only alerts with SET state. CLEARED - Return only alerts with CLEARED state. ALL - Return all alerts."""


# --- restJson1 ser/de ---
def _serialize_json(value: ListMultiplexAlertsRequest) -> dict:
    out: dict = {}
    return out
