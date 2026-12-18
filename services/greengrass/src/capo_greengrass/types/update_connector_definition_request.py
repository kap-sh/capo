"""Generated from Smithy shape ``com.amazonaws.greengrass#UpdateConnectorDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class UpdateConnectorDefinitionRequest(TypedDict, closed=True):
    connector_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the connector definition."""
    name: NotRequired["capo_greengrass.types.__string.__string"]
    """The name of the definition."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateConnectorDefinitionRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


def deserialize_json(data: dict) -> UpdateConnectorDefinitionRequest:
    out: UpdateConnectorDefinitionRequest = {}  # type: ignore[typeddict-item]
    if data.get("ConnectorDefinitionId") is not None:
        out["connector_definition_id"] = data["ConnectorDefinitionId"]
    else:
        out["connector_definition_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
