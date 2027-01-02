"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentRuntimeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agent_runtime

AgentRuntimeList: TypeAlias = list["capo_workspaces.types.agent_runtime.AgentRuntime"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgentRuntimeList:
    import capo_workspaces.types.agent_runtime

    out: AgentRuntimeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.agent_runtime._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgentRuntimeList:
    import capo_workspaces.types.agent_runtime

    out: AgentRuntimeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.agent_runtime._deserialize_cbor(item))
    return out
