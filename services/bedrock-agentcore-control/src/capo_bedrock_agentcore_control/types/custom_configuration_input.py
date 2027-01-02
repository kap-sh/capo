"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CustomConfigurationInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.episodic_override_configuration_input
    import capo_bedrock_agentcore_control.types.self_managed_configuration_input
    import capo_bedrock_agentcore_control.types.semantic_override_configuration_input
    import capo_bedrock_agentcore_control.types.summary_override_configuration_input
    import capo_bedrock_agentcore_control.types.user_preference_override_configuration_input


class CustomConfigurationInputSemanticOverrideMember(TypedDict, closed=True):
    semanticOverride: "capo_bedrock_agentcore_control.types.semantic_override_configuration_input.SemanticOverrideConfigurationInput"


class CustomConfigurationInputSummaryOverrideMember(TypedDict, closed=True):
    summaryOverride: "capo_bedrock_agentcore_control.types.summary_override_configuration_input.SummaryOverrideConfigurationInput"


class CustomConfigurationInputUserPreferenceOverrideMember(TypedDict, closed=True):
    userPreferenceOverride: "capo_bedrock_agentcore_control.types.user_preference_override_configuration_input.UserPreferenceOverrideConfigurationInput"


class CustomConfigurationInputEpisodicOverrideMember(TypedDict, closed=True):
    episodicOverride: "capo_bedrock_agentcore_control.types.episodic_override_configuration_input.EpisodicOverrideConfigurationInput"


class CustomConfigurationInputSelfManagedConfigurationMember(TypedDict, closed=True):
    selfManagedConfiguration: "capo_bedrock_agentcore_control.types.self_managed_configuration_input.SelfManagedConfigurationInput"


CustomConfigurationInput: TypeAlias = (
    CustomConfigurationInputSemanticOverrideMember
    | CustomConfigurationInputSummaryOverrideMember
    | CustomConfigurationInputUserPreferenceOverrideMember
    | CustomConfigurationInputEpisodicOverrideMember
    | CustomConfigurationInputSelfManagedConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CustomConfigurationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CustomConfigurationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "semanticOverride" in value:
        import capo_bedrock_agentcore_control.types.semantic_override_configuration_input

        return {
            "semanticOverride": capo_bedrock_agentcore_control.types.semantic_override_configuration_input._serialize_json(
                value["semanticOverride"]
            )
        }
    elif "summaryOverride" in value:
        import capo_bedrock_agentcore_control.types.summary_override_configuration_input

        return {
            "summaryOverride": capo_bedrock_agentcore_control.types.summary_override_configuration_input._serialize_json(
                value["summaryOverride"]
            )
        }
    elif "userPreferenceOverride" in value:
        import capo_bedrock_agentcore_control.types.user_preference_override_configuration_input

        return {
            "userPreferenceOverride": capo_bedrock_agentcore_control.types.user_preference_override_configuration_input._serialize_json(
                value["userPreferenceOverride"]
            )
        }
    elif "episodicOverride" in value:
        import capo_bedrock_agentcore_control.types.episodic_override_configuration_input

        return {
            "episodicOverride": capo_bedrock_agentcore_control.types.episodic_override_configuration_input._serialize_json(
                value["episodicOverride"]
            )
        }
    elif "selfManagedConfiguration" in value:
        import capo_bedrock_agentcore_control.types.self_managed_configuration_input

        return {
            "selfManagedConfiguration": capo_bedrock_agentcore_control.types.self_managed_configuration_input._serialize_json(
                value["selfManagedConfiguration"]
            )
        }
    else:
        raise SerializationError("CustomConfigurationInput: no variant present")


def _redact_sensitive(value: CustomConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "semanticOverride" in value:
        import capo_bedrock_agentcore_control.types.semantic_override_configuration_input

        out["semanticOverride"] = (
            capo_bedrock_agentcore_control.types.semantic_override_configuration_input._redact_sensitive(
                value["semanticOverride"]
            )
        )
    if "summaryOverride" in value:
        import capo_bedrock_agentcore_control.types.summary_override_configuration_input

        out["summaryOverride"] = (
            capo_bedrock_agentcore_control.types.summary_override_configuration_input._redact_sensitive(
                value["summaryOverride"]
            )
        )
    if "userPreferenceOverride" in value:
        import capo_bedrock_agentcore_control.types.user_preference_override_configuration_input

        out["userPreferenceOverride"] = (
            capo_bedrock_agentcore_control.types.user_preference_override_configuration_input._redact_sensitive(
                value["userPreferenceOverride"]
            )
        )
    if "episodicOverride" in value:
        import capo_bedrock_agentcore_control.types.episodic_override_configuration_input

        out["episodicOverride"] = (
            capo_bedrock_agentcore_control.types.episodic_override_configuration_input._redact_sensitive(
                value["episodicOverride"]
            )
        )
    return out
