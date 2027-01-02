"""Generated from Smithy shape ``com.amazonaws.pcaconnectorscep#GetConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_scep.types.connector


class GetConnectorResponse(TypedDict, closed=True):
    connector: NotRequired["capo_pca_connector_scep.types.connector.Connector"]
    """<p>The properties of the connector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetConnectorResponse:
    out: GetConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Connector") is not None:
        import capo_pca_connector_scep.types.connector

        out["connector"] = capo_pca_connector_scep.types.connector._deserialize_json(
            data["Connector"]
        )
    return out
