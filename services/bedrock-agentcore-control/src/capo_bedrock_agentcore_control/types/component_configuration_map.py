"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ComponentConfigurationMap``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.component_configuration
    import capo_bedrock_agentcore_control.types.component_identifier

ComponentConfigurationMap: TypeAlias = dict[
    "capo_bedrock_agentcore_control.types.component_identifier.ComponentIdentifier",
    "capo_bedrock_agentcore_control.types.component_configuration.ComponentConfiguration",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ComponentConfigurationMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_bedrock_agentcore_control.types.component_configuration

        out[key] = (
            capo_bedrock_agentcore_control.types.component_configuration._serialize_json(
                value
            )
        )
    return out


def _deserialize_json(data: dict) -> ComponentConfigurationMap:
    out: ComponentConfigurationMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock_agentcore_control.types.component_configuration

        out[key] = (
            capo_bedrock_agentcore_control.types.component_configuration._deserialize_json(
                value
            )
        )
    return out


def _redact_sensitive(value: ComponentConfigurationMap) -> dict[str, Any]:
    return dict.fromkeys(value, "*** Sensitive Data Redacted ***")
