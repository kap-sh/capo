"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetEnvironmentsForNetworkConnectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.network_connector_name
    import capo_amplifygen3.types.next_token


class GetEnvironmentsForNetworkConnectorRequest(TypedDict, closed=True):
    network_connector_name: (
        "capo_amplifygen3.types.network_connector_name.NetworkConnectorName"
    )
    """<p>The name of the network connector.</p>"""
    max_results: NotRequired["capo_amplifygen3.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single response.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetEnvironmentsForNetworkConnectorRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetEnvironmentsForNetworkConnectorRequest:
    out: GetEnvironmentsForNetworkConnectorRequest = {}  # type: ignore[typeddict-item]
    if data.get("NetworkConnectorName") is not None:
        out["network_connector_name"] = data["NetworkConnectorName"]
    else:
        out["network_connector_name"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
