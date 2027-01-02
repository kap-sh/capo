"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticPersonaConfigurationSummaryPage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_persona_configuration_summary

AgenticPersonaConfigurationSummaryPage: TypeAlias = list[
    "capo_workspaces.types.agentic_persona_configuration_summary.AgenticPersonaConfigurationSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgenticPersonaConfigurationSummaryPage:
    import capo_workspaces.types.agentic_persona_configuration_summary

    out: AgenticPersonaConfigurationSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_persona_configuration_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgenticPersonaConfigurationSummaryPage:
    import capo_workspaces.types.agentic_persona_configuration_summary

    out: AgenticPersonaConfigurationSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_persona_configuration_summary._deserialize_cbor(
                item
            )
        )
    return out
