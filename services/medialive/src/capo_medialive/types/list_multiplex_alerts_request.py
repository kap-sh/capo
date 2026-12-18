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
def serialize_json(value: ListMultiplexAlertsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListMultiplexAlertsRequest:
    out: ListMultiplexAlertsRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("MultiplexId") is not None:
        out["multiplex_id"] = data["MultiplexId"]
    else:
        out["multiplex_id"] = ""
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("StateFilter") is not None:
        out["state_filter"] = data["StateFilter"]
    return out
