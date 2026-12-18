"""Generated from Smithy shape ``com.amazonaws.greengrass#DeleteLoggerDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class DeleteLoggerDefinitionRequest(TypedDict, closed=True):
    logger_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the logger definition."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteLoggerDefinitionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteLoggerDefinitionRequest:
    out: DeleteLoggerDefinitionRequest = {}  # type: ignore[typeddict-item]
    if data.get("LoggerDefinitionId") is not None:
        out["logger_definition_id"] = data["LoggerDefinitionId"]
    else:
        out["logger_definition_id"] = ""
    return out
