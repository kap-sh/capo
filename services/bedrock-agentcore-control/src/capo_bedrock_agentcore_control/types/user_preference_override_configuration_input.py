"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UserPreferenceOverrideConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.user_preference_override_consolidation_configuration_input
    import capo_bedrock_agentcore_control.types.user_preference_override_extraction_configuration_input


class UserPreferenceOverrideConfigurationInput(TypedDict, closed=True):
    extraction: NotRequired[
        "capo_bedrock_agentcore_control.types.user_preference_override_extraction_configuration_input.UserPreferenceOverrideExtractionConfigurationInput"
    ]
    """<p>The extraction configuration for a user preference override.</p>"""
    consolidation: NotRequired[
        "capo_bedrock_agentcore_control.types.user_preference_override_consolidation_configuration_input.UserPreferenceOverrideConsolidationConfigurationInput"
    ]
    """<p>The consolidation configuration for a user preference override.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UserPreferenceOverrideConfigurationInput) -> dict:
    out: dict = {}
    if "extraction" in value:
        import capo_bedrock_agentcore_control.types.user_preference_override_extraction_configuration_input

        out["extraction"] = (
            capo_bedrock_agentcore_control.types.user_preference_override_extraction_configuration_input._serialize_json(
                value["extraction"]
            )
        )
    if "consolidation" in value:
        import capo_bedrock_agentcore_control.types.user_preference_override_consolidation_configuration_input

        out["consolidation"] = (
            capo_bedrock_agentcore_control.types.user_preference_override_consolidation_configuration_input._serialize_json(
                value["consolidation"]
            )
        )
    return out


def _redact_sensitive(
    value: UserPreferenceOverrideConfigurationInput,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "extraction" in value:
        import capo_bedrock_agentcore_control.types.user_preference_override_extraction_configuration_input

        out["extraction"] = (
            capo_bedrock_agentcore_control.types.user_preference_override_extraction_configuration_input._redact_sensitive(
                value["extraction"]
            )
        )
    if "consolidation" in value:
        import capo_bedrock_agentcore_control.types.user_preference_override_consolidation_configuration_input

        out["consolidation"] = (
            capo_bedrock_agentcore_control.types.user_preference_override_consolidation_configuration_input._redact_sensitive(
                value["consolidation"]
            )
        )
    return out
