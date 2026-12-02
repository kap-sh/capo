"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListNetworkConnectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.network_connector_summary_list
    import capo_amplifygen3.types.next_token


class ListNetworkConnectorsResponse(TypedDict, closed=True):
    network_connectors: "capo_amplifygen3.types.network_connector_summary_list.NetworkConnectorSummaryList"
    """<p>The network connectors.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListNetworkConnectorsResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.network_connector_summary_list

    out["NetworkConnectors"] = (
        capo_amplifygen3.types.network_connector_summary_list.serialize_json(
            value["network_connectors"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListNetworkConnectorsResponse:
    out: ListNetworkConnectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NetworkConnectors") is not None:
        import capo_amplifygen3.types.network_connector_summary_list

        out["network_connectors"] = (
            capo_amplifygen3.types.network_connector_summary_list.deserialize_json(
                data["NetworkConnectors"]
            )
        )
    else:
        out["network_connectors"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
