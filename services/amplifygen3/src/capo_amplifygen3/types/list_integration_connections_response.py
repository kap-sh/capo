"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListIntegrationConnectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_connection_summary_list
    import capo_amplifygen3.types.next_token


class ListIntegrationConnectionsResponse(TypedDict, closed=True):
    integration_connections: "capo_amplifygen3.types.integration_connection_summary_list.IntegrationConnectionSummaryList"
    """<p>The integration connections.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListIntegrationConnectionsResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.integration_connection_summary_list

    out["IntegrationConnections"] = (
        capo_amplifygen3.types.integration_connection_summary_list.serialize_json(
            value["integration_connections"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListIntegrationConnectionsResponse:
    out: ListIntegrationConnectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationConnections") is not None:
        import capo_amplifygen3.types.integration_connection_summary_list

        out["integration_connections"] = (
            capo_amplifygen3.types.integration_connection_summary_list.deserialize_json(
                data["IntegrationConnections"]
            )
        )
    else:
        out["integration_connections"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
