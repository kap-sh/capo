"""Generated from Smithy shape ``com.amazonaws.greengrass#UpdateLoggerDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class UpdateLoggerDefinitionRequest(TypedDict, closed=True):
    logger_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the logger definition."""
    name: NotRequired["capo_greengrass.types.__string.__string"]
    """The name of the definition."""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateLoggerDefinitionRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out
