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
    if data.get("managedApiId") is not None:
        out["managed_api_id"] = data["managedApiId"]
    else:
        out["managed_api_id"] = ""
    if data.get("startedAfter") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["started_after"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["startedAfter"]
        )
    if data.get("startedBefore") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["started_before"] = (
            capo_apiportal.types._prelude.timestamp.deserialize_json(
                data["startedBefore"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
