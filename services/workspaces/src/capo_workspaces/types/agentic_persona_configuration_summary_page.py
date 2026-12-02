"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticPersonaConfigurationSummaryPage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_persona_configuration_summary

AgenticPersonaConfigurationSummaryPage: TypeAlias = list[
    "capo_workspaces.types.agentic_persona_configuration_summary.AgenticPersonaConfigurationSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticPersonaConfigurationSummaryPage) -> list:
    import capo_workspaces.types.agentic_persona_configuration_summary

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.agentic_persona_configuration_summary.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> AgenticPersonaConfigurationSummaryPage:
    import capo_workspaces.types.agentic_persona_configuration_summary

    out: AgenticPersonaConfigurationSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_persona_configuration_summary.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticPersonaConfigurationSummaryPage) -> list:
    import capo_workspaces.types.agentic_persona_configuration_summary

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.agentic_persona_configuration_summary.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> AgenticPersonaConfigurationSummaryPage:
    import capo_workspaces.types.agentic_persona_configuration_summary

    out: AgenticPersonaConfigurationSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_persona_configuration_summary.deserialize_cbor(
                item
            )
        )
    return out
