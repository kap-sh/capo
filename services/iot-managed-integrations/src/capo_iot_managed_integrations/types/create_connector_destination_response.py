"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#CreateConnectorDestinationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.connector_destination_id


class CreateConnectorDestinationResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_iot_managed_integrations.types.connector_destination_id.ConnectorDestinationId"
    ]
    """<p>The identifier of the C2C connector destination creation request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateConnectorDestinationResponse:
    out: CreateConnectorDestinationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
