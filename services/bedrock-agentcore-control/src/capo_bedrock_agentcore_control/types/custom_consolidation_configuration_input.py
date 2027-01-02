"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CustomConsolidationConfigurationInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.episodic_override_consolidation_configuration_input
    import capo_bedrock_agentcore_control.types.semantic_override_consolidation_configuration_input
    import capo_bedrock_agentcore_control.types.summary_override_consolidation_configuration_input
    import capo_bedrock_agentcore_control.types.user_preference_override_consolidation_configuration_input


class CustomConsolidationConfigurationInputSemanticConsolidationOverrideMember(
    TypedDict, closed=True
):
    semanticConsolidationOverride: "capo_bedrock_agentcore_control.types.semantic_override_consolidation_configuration_input.SemanticOverrideConsolidationConfigurationInput"


class CustomConsolidationConfigurationInputSummaryConsolidationOverrideMember(
    TypedDict, closed=True
):
    summaryConsolidationOverride: "capo_bedrock_agentcore_control.types.summary_override_consolidation_configuration_input.SummaryOverrideConsolidationConfigurationInput"


class CustomConsolidationConfigurationInputUserPreferenceConsolidationOverrideMember(
    TypedDict, closed=True
):
    userPreferenceConsolidationOverride: "capo_bedrock_agentcore_control.types.user_preference_override_consolidation_configuration_input.UserPreferenceOverrideConsolidationConfigurationInput"


class CustomConsolidationConfigurationInputEpisodicConsolidationOverrideMember(
    TypedDict, closed=True
):
    episodicConsolidationOverride: "capo_bedrock_agentcore_control.types.episodic_override_consolidation_configuration_input.EpisodicOverrideConsolidationConfigurationInput"


CustomConsolidationConfigurationInput: TypeAlias = (
    CustomConsolidationConfigurationInputSemanticConsolidationOverrideMember
    | CustomConsolidationConfigurationInputSummaryConsolidationOverrideMember
    | CustomConsolidationConfigurationInputUserPreferenceConsolidationOverrideMember
    | CustomConsolidationConfigurationInputEpisodicConsolidationOverrideMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CustomConsolidationConfigurationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CustomConsolidationConfigurationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "semanticConsolidationOverride" in value:
        import capo_bedrock_agentcore_control.types.semantic_override_consolidation_configuration_input

        return {
            "semanticConsolidationOverride": capo_bedrock_agentcore_control.types.semantic_override_consolidation_configuration_input._serialize_json(
                value["semanticConsolidationOverride"]
            )
        }
    elif "summaryConsolidationOverride" in value:
        import capo_bedrock_agentcore_control.types.summary_override_consolidation_configuration_input

        return {
            "summaryConsolidationOverride": capo_bedrock_agentcore_control.types.summary_override_consolidation_configuration_input._serialize_json(
                value["summaryConsolidationOverride"]
            )
        }
    elif "userPreferenceConsolidationOverride" in value:
        import capo_bedrock_agentcore_control.types.user_preference_override_consolidation_configuration_input

        return {
            "userPreferenceConsolidationOverride": capo_bedrock_agentcore_control.types.user_preference_override_consolidation_configuration_input._serialize_json(
                value["userPreferenceConsolidationOverride"]
            )
        }
    elif "episodicConsolidationOverride" in value:
        import capo_bedrock_agentcore_control.types.episodic_override_consolidation_configuration_input

        return {
            "episodicConsolidationOverride": capo_bedrock_agentcore_control.types.episodic_override_consolidation_configuration_input._serialize_json(
                value["episodicConsolidationOverride"]
            )
        }
    else:
        raise SerializationError(
            "CustomConsolidationConfigurationInput: no variant present"
        )


def _redact_sensitive(value: CustomConsolidationConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "semanticConsolidationOverride" in value:
        import capo_bedrock_agentcore_control.types.semantic_override_consolidation_configuration_input

        out["semanticConsolidationOverride"] = (
            capo_bedrock_agentcore_control.types.semantic_override_consolidation_configuration_input._redact_sensitive(
                value["semanticConsolidationOverride"]
            )
        )
    if "summaryConsolidationOverride" in value:
        import capo_bedrock_agentcore_control.types.summary_override_consolidation_configuration_input

        out["summaryConsolidationOverride"] = (
            capo_bedrock_agentcore_control.types.summary_override_consolidation_configuration_input._redact_sensitive(
                value["summaryConsolidationOverride"]
            )
        )
    if "userPreferenceConsolidationOverride" in value:
        import capo_bedrock_agentcore_control.types.user_preference_override_consolidation_configuration_input

        out["userPreferenceConsolidationOverride"] = (
            capo_bedrock_agentcore_control.types.user_preference_override_consolidation_configuration_input._redact_sensitive(
                value["userPreferenceConsolidationOverride"]
            )
        )
    if "episodicConsolidationOverride" in value:
        import capo_bedrock_agentcore_control.types.episodic_override_consolidation_configuration_input

        out["episodicConsolidationOverride"] = (
            capo_bedrock_agentcore_control.types.episodic_override_consolidation_configuration_input._redact_sensitive(
                value["episodicConsolidationOverride"]
            )
        )
    return out
