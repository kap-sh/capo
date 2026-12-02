"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticPersonaConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_persona_configuration

AgenticPersonaConfigurationList: TypeAlias = list[
    "capo_workspaces.types.agentic_persona_configuration.AgenticPersonaConfiguration"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticPersonaConfigurationList) -> list:
    import capo_workspaces.types.agentic_persona_configuration

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.agentic_persona_configuration.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> AgenticPersonaConfigurationList:
    import capo_workspaces.types.agentic_persona_configuration

    out: AgenticPersonaConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_persona_configuration.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticPersonaConfigurationList) -> list:
    import capo_workspaces.types.agentic_persona_configuration

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.agentic_persona_configuration.serialize_cbor(item)
        )
    return out


def deserialize_cbor(data: list) -> AgenticPersonaConfigurationList:
    import capo_workspaces.types.agentic_persona_configuration

    out: AgenticPersonaConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_persona_configuration.deserialize_cbor(item)
        )
    return out
