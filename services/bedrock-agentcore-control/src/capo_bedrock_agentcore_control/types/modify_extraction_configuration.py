"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ModifyExtractionConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.custom_extraction_configuration_input


class ModifyExtractionConfigurationCustomExtractionConfigurationMember(
    TypedDict, closed=True
):
    customExtractionConfiguration: "capo_bedrock_agentcore_control.types.custom_extraction_configuration_input.CustomExtractionConfigurationInput"


ModifyExtractionConfiguration: TypeAlias = (
    ModifyExtractionConfigurationCustomExtractionConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ModifyExtractionConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ModifyExtractionConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "customExtractionConfiguration" in value:
        import capo_bedrock_agentcore_control.types.custom_extraction_configuration_input

        return {
            "customExtractionConfiguration": capo_bedrock_agentcore_control.types.custom_extraction_configuration_input._serialize_json(
                value["customExtractionConfiguration"]
            )
        }
    else:
        raise SerializationError("ModifyExtractionConfiguration: no variant present")


def _redact_sensitive(value: ModifyExtractionConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "customExtractionConfiguration" in value:
        import capo_bedrock_agentcore_control.types.custom_extraction_configuration_input

        out["customExtractionConfiguration"] = (
            capo_bedrock_agentcore_control.types.custom_extraction_configuration_input._redact_sensitive(
                value["customExtractionConfiguration"]
            )
        )
    return out
