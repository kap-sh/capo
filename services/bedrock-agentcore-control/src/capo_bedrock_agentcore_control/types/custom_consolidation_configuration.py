"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CustomConsolidationConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.episodic_consolidation_override
    import capo_bedrock_agentcore_control.types.semantic_consolidation_override
    import capo_bedrock_agentcore_control.types.summary_consolidation_override
    import capo_bedrock_agentcore_control.types.user_preference_consolidation_override


class CustomConsolidationConfigurationSemanticConsolidationOverrideMember(
    TypedDict, closed=True
):
    semanticConsolidationOverride: "capo_bedrock_agentcore_control.types.semantic_consolidation_override.SemanticConsolidationOverride"


class CustomConsolidationConfigurationSummaryConsolidationOverrideMember(
    TypedDict, closed=True
):
    summaryConsolidationOverride: "capo_bedrock_agentcore_control.types.summary_consolidation_override.SummaryConsolidationOverride"


class CustomConsolidationConfigurationUserPreferenceConsolidationOverrideMember(
    TypedDict, closed=True
):
    userPreferenceConsolidationOverride: "capo_bedrock_agentcore_control.types.user_preference_consolidation_override.UserPreferenceConsolidationOverride"


class CustomConsolidationConfigurationEpisodicConsolidationOverrideMember(
    TypedDict, closed=True
):
    episodicConsolidationOverride: "capo_bedrock_agentcore_control.types.episodic_consolidation_override.EpisodicConsolidationOverride"


CustomConsolidationConfiguration: TypeAlias = (
    CustomConsolidationConfigurationSemanticConsolidationOverrideMember
    | CustomConsolidationConfigurationSummaryConsolidationOverrideMember
    | CustomConsolidationConfigurationUserPreferenceConsolidationOverrideMember
    | CustomConsolidationConfigurationEpisodicConsolidationOverrideMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomConsolidationConfiguration:
    if data.get("semanticConsolidationOverride") is not None:
        import capo_bedrock_agentcore_control.types.semantic_consolidation_override

        return {
            "semanticConsolidationOverride": capo_bedrock_agentcore_control.types.semantic_consolidation_override._deserialize_json(
                data["semanticConsolidationOverride"]
            )
        }
    elif data.get("summaryConsolidationOverride") is not None:
        import capo_bedrock_agentcore_control.types.summary_consolidation_override

        return {
            "summaryConsolidationOverride": capo_bedrock_agentcore_control.types.summary_consolidation_override._deserialize_json(
                data["summaryConsolidationOverride"]
            )
        }
    elif data.get("userPreferenceConsolidationOverride") is not None:
        import capo_bedrock_agentcore_control.types.user_preference_consolidation_override

        return {
            "userPreferenceConsolidationOverride": capo_bedrock_agentcore_control.types.user_preference_consolidation_override._deserialize_json(
                data["userPreferenceConsolidationOverride"]
            )
        }
    elif data.get("episodicConsolidationOverride") is not None:
        import capo_bedrock_agentcore_control.types.episodic_consolidation_override

        return {
            "episodicConsolidationOverride": capo_bedrock_agentcore_control.types.episodic_consolidation_override._deserialize_json(
                data["episodicConsolidationOverride"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "CustomConsolidationConfiguration: no recognized variant key"
        )


def _redact_sensitive(value: CustomConsolidationConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "semanticConsolidationOverride" in value:
        import capo_bedrock_agentcore_control.types.semantic_consolidation_override

        out["semanticConsolidationOverride"] = (
            capo_bedrock_agentcore_control.types.semantic_consolidation_override._redact_sensitive(
                value["semanticConsolidationOverride"]
            )
        )
    if "summaryConsolidationOverride" in value:
        import capo_bedrock_agentcore_control.types.summary_consolidation_override

        out["summaryConsolidationOverride"] = (
            capo_bedrock_agentcore_control.types.summary_consolidation_override._redact_sensitive(
                value["summaryConsolidationOverride"]
            )
        )
    if "userPreferenceConsolidationOverride" in value:
        import capo_bedrock_agentcore_control.types.user_preference_consolidation_override

        out["userPreferenceConsolidationOverride"] = (
            capo_bedrock_agentcore_control.types.user_preference_consolidation_override._redact_sensitive(
                value["userPreferenceConsolidationOverride"]
            )
        )
    if "episodicConsolidationOverride" in value:
        import capo_bedrock_agentcore_control.types.episodic_consolidation_override

        out["episodicConsolidationOverride"] = (
            capo_bedrock_agentcore_control.types.episodic_consolidation_override._redact_sensitive(
                value["episodicConsolidationOverride"]
            )
        )
    return out
