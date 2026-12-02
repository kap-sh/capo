"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentRuntimeErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agent_runtime_error

AgentRuntimeErrorList: TypeAlias = list[
    "capo_workspaces.types.agent_runtime_error.AgentRuntimeError"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgentRuntimeErrorList) -> list:
    import capo_workspaces.types.agent_runtime_error

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.agent_runtime_error.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> AgentRuntimeErrorList:
    import capo_workspaces.types.agent_runtime_error

    out: AgentRuntimeErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agent_runtime_error.deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgentRuntimeErrorList) -> list:
    import capo_workspaces.types.agent_runtime_error

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.agent_runtime_error.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AgentRuntimeErrorList:
    import capo_workspaces.types.agent_runtime_error

    out: AgentRuntimeErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.agent_runtime_error.deserialize_cbor(item))
    return out
