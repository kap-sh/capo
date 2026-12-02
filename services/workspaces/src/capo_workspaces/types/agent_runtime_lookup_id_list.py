"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentRuntimeLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agent_runtime_id

AgentRuntimeLookupIdList: TypeAlias = list[
    "capo_workspaces.types.agent_runtime_id.AgentRuntimeId"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgentRuntimeLookupIdList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> AgentRuntimeLookupIdList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgentRuntimeLookupIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> AgentRuntimeLookupIdList:
    return [item for item in data if item is not None]
