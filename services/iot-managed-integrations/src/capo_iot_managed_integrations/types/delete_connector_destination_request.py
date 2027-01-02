"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DeleteConnectorDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.connector_destination_id


class DeleteConnectorDestinationRequest(TypedDict, closed=True):
    identifier: "capo_iot_managed_integrations.types.connector_destination_id.ConnectorDestinationId"
    """<p>The identifier of the connector destination.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteConnectorDestinationRequest) -> dict:
    out: dict = {}
    return out
