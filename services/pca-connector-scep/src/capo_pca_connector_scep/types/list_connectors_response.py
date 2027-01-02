"""Generated from Smithy shape ``com.amazonaws.pcaconnectorscep#ListConnectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_scep.types.connector_list
    import capo_pca_connector_scep.types.next_token


class ListConnectorsResponse(TypedDict, closed=True):
    connectors: NotRequired[
        "capo_pca_connector_scep.types.connector_list.ConnectorList"
    ]
    """<p>The connectors belonging to your Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_pca_connector_scep.types.next_token.NextToken"]
    """<p>When you request a list of objects with a <code>MaxResults</code> setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Connector for SCEP returns a <code>NextToken</code> value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConnectorsResponse:
    out: ListConnectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Connectors") is not None:
        import capo_pca_connector_scep.types.connector_list

        out["connectors"] = (
            capo_pca_connector_scep.types.connector_list._deserialize_json(
                data["Connectors"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
