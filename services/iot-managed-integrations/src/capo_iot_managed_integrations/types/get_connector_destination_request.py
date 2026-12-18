"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#GetConnectorDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.connector_destination_id


class GetConnectorDestinationRequest(TypedDict, closed=True):
    identifier: "capo_iot_managed_integrations.types.connector_destination_id.ConnectorDestinationId"
    """<p>The identifier of the C2C connector destination.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetConnectorDestinationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetConnectorDestinationRequest:
    out: GetConnectorDestinationRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    return out
