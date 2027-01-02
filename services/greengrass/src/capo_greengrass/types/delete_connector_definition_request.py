"""Generated from Smithy shape ``com.amazonaws.greengrass#DeleteConnectorDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class DeleteConnectorDefinitionRequest(TypedDict, closed=True):
    connector_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the connector definition."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteConnectorDefinitionRequest) -> dict:
    out: dict = {}
    return out
