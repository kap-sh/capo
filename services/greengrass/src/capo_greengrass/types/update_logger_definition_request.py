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
def serialize_json(value: UpdateLoggerDefinitionRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


def deserialize_json(data: dict) -> UpdateLoggerDefinitionRequest:
    out: UpdateLoggerDefinitionRequest = {}  # type: ignore[typeddict-item]
    if data.get("LoggerDefinitionId") is not None:
        out["logger_definition_id"] = data["LoggerDefinitionId"]
    else:
        out["logger_definition_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
