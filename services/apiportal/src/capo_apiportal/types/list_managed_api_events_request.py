"""Generated from Smithy shape ``com.amazonaws.apiportal#ListManagedApiEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.managed_api_event_max_results
    import capo_apiportal.types.managed_api_id
    import capo_apiportal.types.next_token


class ListManagedApiEventsRequest(TypedDict, closed=True):
    managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId"
    """The identifier of the Managed API."""
    started_after: NotRequired["datetime.datetime"]
    """Inclusive lower bound on each event's start time; only events that started at or after this time are returned. Optional; defaults to 30 days before the current time."""
    started_before: NotRequired["datetime.datetime"]
    """Exclusive upper bound on each event's start time; only events that started before this time are returned. Optional; defaults to the current time."""
    max_results: NotRequired[
        "capo_apiportal.types.managed_api_event_max_results.ManagedApiEventMaxResults"
    ]
    """The maximum number of results to return in one page, from 1 to 20."""
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The pagination token returned by a previous call. Omit it to get the first page."""


# --- restJson1 ser/de ---
def serialize_json(value: ListManagedApiEventsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListManagedApiEventsRequest:
    out: ListManagedApiEventsRequest = {}  # type: ignore[typeddict-item]
    return out
