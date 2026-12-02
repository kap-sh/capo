"""Generated from Smithy shape ``com.amazonaws.apiportal#ListDiscoveryStatusesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.discovery_status_list
    import capo_apiportal.types.next_token


class ListDiscoveryStatusesResponse(TypedDict, closed=True):
    items: "capo_apiportal.types.discovery_status_list.DiscoveryStatusList"
    """The discovery status for each account and discovery source."""
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The token to pass in the next request to get the next page. Absent when there are no more results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListDiscoveryStatusesResponse) -> dict:
    out: dict = {}
    import capo_apiportal.types.discovery_status_list

    out["items"] = capo_apiportal.types.discovery_status_list.serialize_json(
        value["items"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListDiscoveryStatusesResponse:
    out: ListDiscoveryStatusesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_apiportal.types.discovery_status_list

        out["items"] = capo_apiportal.types.discovery_status_list.deserialize_json(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
