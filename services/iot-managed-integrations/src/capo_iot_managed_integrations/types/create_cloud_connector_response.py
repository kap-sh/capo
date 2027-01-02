"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#CreateCloudConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.cloud_connector_id


class CreateCloudConnectorResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_iot_managed_integrations.types.cloud_connector_id.CloudConnectorId"
    ]
    """<p>The unique identifier assigned to the newly created cloud connector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCloudConnectorResponse:
    out: CreateCloudConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
