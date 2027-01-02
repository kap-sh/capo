"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentRuntimeLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agent_runtime_id

AgentRuntimeLookupIdList: TypeAlias = list[
    "capo_workspaces.types.agent_runtime_id.AgentRuntimeId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgentRuntimeLookupIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgentRuntimeLookupIdList) -> list:
    return list(value)
