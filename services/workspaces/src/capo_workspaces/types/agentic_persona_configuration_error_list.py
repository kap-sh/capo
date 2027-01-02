"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticPersonaConfigurationErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_persona_configuration_error

AgenticPersonaConfigurationErrorList: TypeAlias = list[
    "capo_workspaces.types.agentic_persona_configuration_error.AgenticPersonaConfigurationError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgenticPersonaConfigurationErrorList:
    import capo_workspaces.types.agentic_persona_configuration_error

    out: AgenticPersonaConfigurationErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_persona_configuration_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgenticPersonaConfigurationErrorList:
    import capo_workspaces.types.agentic_persona_configuration_error

    out: AgenticPersonaConfigurationErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_persona_configuration_error._deserialize_cbor(
                item
            )
        )
    return out
