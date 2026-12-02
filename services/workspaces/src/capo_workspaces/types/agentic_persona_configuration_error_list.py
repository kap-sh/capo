"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticPersonaConfigurationErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_persona_configuration_error

AgenticPersonaConfigurationErrorList: TypeAlias = list[
    "capo_workspaces.types.agentic_persona_configuration_error.AgenticPersonaConfigurationError"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticPersonaConfigurationErrorList) -> list:
    import capo_workspaces.types.agentic_persona_configuration_error

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.agentic_persona_configuration_error.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> AgenticPersonaConfigurationErrorList:
    import capo_workspaces.types.agentic_persona_configuration_error

    out: AgenticPersonaConfigurationErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_persona_configuration_error.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticPersonaConfigurationErrorList) -> list:
    import capo_workspaces.types.agentic_persona_configuration_error

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.agentic_persona_configuration_error.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> AgenticPersonaConfigurationErrorList:
    import capo_workspaces.types.agentic_persona_configuration_error

    out: AgenticPersonaConfigurationErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_persona_configuration_error.deserialize_cbor(
                item
            )
        )
    return out
