"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CustomExtractionConfigurationInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.episodic_override_extraction_configuration_input
    import capo_bedrock_agentcore_control.types.semantic_override_extraction_configuration_input
    import capo_bedrock_agentcore_control.types.user_preference_override_extraction_configuration_input


class CustomExtractionConfigurationInputSemanticExtractionOverrideMember(
    TypedDict, closed=True
):
    semanticExtractionOverride: "capo_bedrock_agentcore_control.types.semantic_override_extraction_configuration_input.SemanticOverrideExtractionConfigurationInput"


class CustomExtractionConfigurationInputUserPreferenceExtractionOverrideMember(
    TypedDict, closed=True
):
    userPreferenceExtractionOverride: "capo_bedrock_agentcore_control.types.user_preference_override_extraction_configuration_input.UserPreferenceOverrideExtractionConfigurationInput"


class CustomExtractionConfigurationInputEpisodicExtractionOverrideMember(
    TypedDict, closed=True
):
    episodicExtractionOverride: "capo_bedrock_agentcore_control.types.episodic_override_extraction_configuration_input.EpisodicOverrideExtractionConfigurationInput"


CustomExtractionConfigurationInput: TypeAlias = (
    CustomExtractionConfigurationInputSemanticExtractionOverrideMember
    | CustomExtractionConfigurationInputUserPreferenceExtractionOverrideMember
    | CustomExtractionConfigurationInputEpisodicExtractionOverrideMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CustomExtractionConfigurationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CustomExtractionConfigurationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "semanticExtractionOverride" in value:
        import capo_bedrock_agentcore_control.types.semantic_override_extraction_configuration_input

        return {
            "semanticExtractionOverride": capo_bedrock_agentcore_control.types.semantic_override_extraction_configuration_input._serialize_json(
                value["semanticExtractionOverride"]
            )
        }
    elif "userPreferenceExtractionOverride" in value:
        import capo_bedrock_agentcore_control.types.user_preference_override_extraction_configuration_input

        return {
            "userPreferenceExtractionOverride": capo_bedrock_agentcore_control.types.user_preference_override_extraction_configuration_input._serialize_json(
                value["userPreferenceExtractionOverride"]
            )
        }
    elif "episodicExtractionOverride" in value:
        import capo_bedrock_agentcore_control.types.episodic_override_extraction_configuration_input

        return {
            "episodicExtractionOverride": capo_bedrock_agentcore_control.types.episodic_override_extraction_configuration_input._serialize_json(
                value["episodicExtractionOverride"]
            )
        }
    else:
        raise SerializationError(
            "CustomExtractionConfigurationInput: no variant present"
        )


def _redact_sensitive(value: CustomExtractionConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "semanticExtractionOverride" in value:
        import capo_bedrock_agentcore_control.types.semantic_override_extraction_configuration_input

        out["semanticExtractionOverride"] = (
            capo_bedrock_agentcore_control.types.semantic_override_extraction_configuration_input._redact_sensitive(
                value["semanticExtractionOverride"]
            )
        )
    if "userPreferenceExtractionOverride" in value:
        import capo_bedrock_agentcore_control.types.user_preference_override_extraction_configuration_input

        out["userPreferenceExtractionOverride"] = (
            capo_bedrock_agentcore_control.types.user_preference_override_extraction_configuration_input._redact_sensitive(
                value["userPreferenceExtractionOverride"]
            )
        )
    if "episodicExtractionOverride" in value:
        import capo_bedrock_agentcore_control.types.episodic_override_extraction_configuration_input

        out["episodicExtractionOverride"] = (
            capo_bedrock_agentcore_control.types.episodic_override_extraction_configuration_input._redact_sensitive(
                value["episodicExtractionOverride"]
            )
        )
    return out
