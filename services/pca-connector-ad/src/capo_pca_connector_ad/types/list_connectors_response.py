"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#ListConnectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.connector_list
    import capo_pca_connector_ad.types.next_token


class ListConnectorsResponse(TypedDict, closed=True):
    connectors: NotRequired["capo_pca_connector_ad.types.connector_list.ConnectorList"]
    """<p>Summary information about each connector you have created.</p>"""
    next_token: NotRequired["capo_pca_connector_ad.types.next_token.NextToken"]
    """<p>Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the NextToken parameter from the response you just received.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConnectorsResponse:
    out: ListConnectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Connectors") is not None:
        import capo_pca_connector_ad.types.connector_list

        out["connectors"] = (
            capo_pca_connector_ad.types.connector_list._deserialize_json(
                data["Connectors"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
