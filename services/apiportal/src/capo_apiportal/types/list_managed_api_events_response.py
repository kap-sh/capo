"""Generated from Smithy shape ``com.amazonaws.apiportal#ListManagedApiEventsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.managed_api_event_summary_list
    import capo_apiportal.types.next_token


class ListManagedApiEventsResponse(TypedDict, closed=True):
    items: (
        "capo_apiportal.types.managed_api_event_summary_list.ManagedApiEventSummaryList"
    )
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The token to pass in the next request to get the next page. Absent when there are no more results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListManagedApiEventsResponse) -> dict:
    out: dict = {}
    import capo_apiportal.types.managed_api_event_summary_list

    out["items"] = capo_apiportal.types.managed_api_event_summary_list.serialize_json(
        value["items"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListManagedApiEventsResponse:
    out: ListManagedApiEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_apiportal.types.managed_api_event_summary_list

        out["items"] = (
            capo_apiportal.types.managed_api_event_summary_list.deserialize_json(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
