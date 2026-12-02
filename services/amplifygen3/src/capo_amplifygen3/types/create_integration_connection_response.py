"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateIntegrationConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.connection_id
    import capo_amplifygen3.types.integration_name


class CreateIntegrationConnectionResponse(TypedDict, closed=True):
    connection_id: "capo_amplifygen3.types.connection_id.ConnectionId"
    """<p>The ID of the integration connection.</p>"""
    integration_name: "capo_amplifygen3.types.integration_name.IntegrationName"
    """<p>The name of the integration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateIntegrationConnectionResponse) -> dict:
    out: dict = {}
    out["ConnectionId"] = value["connection_id"]
    out["IntegrationName"] = value["integration_name"]
    return out


def deserialize_json(data: dict) -> CreateIntegrationConnectionResponse:
    out: CreateIntegrationConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionId") is not None:
        out["connection_id"] = data["ConnectionId"]
    else:
        out["connection_id"] = ""
    if data.get("IntegrationName") is not None:
        out["integration_name"] = data["IntegrationName"]
    else:
        out["integration_name"] = ""
    return out
