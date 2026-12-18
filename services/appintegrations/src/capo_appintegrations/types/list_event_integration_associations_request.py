"""Generated from Smithy shape ``com.amazonaws.appintegrations#ListEventIntegrationAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.max_results
    import capo_appintegrations.types.name
    import capo_appintegrations.types.next_token


class ListEventIntegrationAssociationsRequest(TypedDict, closed=True):
    event_integration_name: "capo_appintegrations.types.name.Name"
    """<p>The name of the event integration. </p>"""
    next_token: NotRequired["capo_appintegrations.types.next_token.NextToken"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.</p>"""
    max_results: NotRequired["capo_appintegrations.types.max_results.MaxResults"]
    """<p>The maximum number of results to return per page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListEventIntegrationAssociationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListEventIntegrationAssociationsRequest:
    out: ListEventIntegrationAssociationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("EventIntegrationName") is not None:
        out["event_integration_name"] = data["EventIntegrationName"]
    else:
        out["event_integration_name"] = ""
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
