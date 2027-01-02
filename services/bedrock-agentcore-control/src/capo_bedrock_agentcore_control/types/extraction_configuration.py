"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ExtractionConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.custom_extraction_configuration


class ExtractionConfigurationCustomExtractionConfigurationMember(
    TypedDict, closed=True
):
    customExtractionConfiguration: "capo_bedrock_agentcore_control.types.custom_extraction_configuration.CustomExtractionConfiguration"


ExtractionConfiguration: TypeAlias = (
    ExtractionConfigurationCustomExtractionConfigurationMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExtractionConfiguration:
    if data.get("customExtractionConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.custom_extraction_configuration

        return {
            "customExtractionConfiguration": capo_bedrock_agentcore_control.types.custom_extraction_configuration._deserialize_json(
                data["customExtractionConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ExtractionConfiguration: no recognized variant key")


def _redact_sensitive(value: ExtractionConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "customExtractionConfiguration" in value:
        import capo_bedrock_agentcore_control.types.custom_extraction_configuration

        out["customExtractionConfiguration"] = (
            capo_bedrock_agentcore_control.types.custom_extraction_configuration._redact_sensitive(
                value["customExtractionConfiguration"]
            )
        )
    return out
