"""Generated from Smithy shape ``com.amazonaws.greengrass#GetLoggerDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class GetLoggerDefinitionRequest(TypedDict, closed=True):
    logger_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the logger definition."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetLoggerDefinitionRequest) -> dict:
    out: dict = {}
    return out
