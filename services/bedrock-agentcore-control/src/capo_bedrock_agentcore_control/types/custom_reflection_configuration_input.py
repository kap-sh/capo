"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CustomReflectionConfigurationInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.episodic_override_reflection_configuration_input


class CustomReflectionConfigurationInputEpisodicReflectionOverrideMember(
    TypedDict, closed=True
):
    episodicReflectionOverride: "capo_bedrock_agentcore_control.types.episodic_override_reflection_configuration_input.EpisodicOverrideReflectionConfigurationInput"


CustomReflectionConfigurationInput: TypeAlias = (
    CustomReflectionConfigurationInputEpisodicReflectionOverrideMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CustomReflectionConfigurationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CustomReflectionConfigurationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "episodicReflectionOverride" in value:
        import capo_bedrock_agentcore_control.types.episodic_override_reflection_configuration_input

        return {
            "episodicReflectionOverride": capo_bedrock_agentcore_control.types.episodic_override_reflection_configuration_input._serialize_json(
                value["episodicReflectionOverride"]
            )
        }
    else:
        raise SerializationError(
            "CustomReflectionConfigurationInput: no variant present"
        )


def _redact_sensitive(value: CustomReflectionConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "episodicReflectionOverride" in value:
        import capo_bedrock_agentcore_control.types.episodic_override_reflection_configuration_input

        out["episodicReflectionOverride"] = (
            capo_bedrock_agentcore_control.types.episodic_override_reflection_configuration_input._redact_sensitive(
                value["episodicReflectionOverride"]
            )
        )
    return out
