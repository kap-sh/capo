"""Generated from Smithy shape ``com.amazonaws.apiportal#ListDiscoveryStatusesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.discovery_source
    import capo_apiportal.types.max_results
    import capo_apiportal.types.next_token


class ListDiscoveryStatusesRequest(TypedDict, closed=True):
    discovery_source: NotRequired[
        "capo_apiportal.types.discovery_source.DiscoverySource"
    ]
    max_results: NotRequired["capo_apiportal.types.max_results.MaxResults"]
    """The maximum number of results to return in one page, from 1 to 100."""
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The pagination token returned by a previous call. Omit it to get the first page."""


# --- restJson1 ser/de ---
def serialize_json(value: ListDiscoveryStatusesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDiscoveryStatusesRequest:
    out: ListDiscoveryStatusesRequest = {}  # type: ignore[typeddict-item]
    if data.get("discoverySource") is not None:
        import capo_apiportal.types.discovery_source

        out["discovery_source"] = (
            capo_apiportal.types.discovery_source.deserialize_json(
                data["discoverySource"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
