"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceAgenticContextIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_id

WorkspaceAgenticContextIdList: TypeAlias = list[
    "capo_workspaces.types.agentic_context_id.AgenticContextId"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceAgenticContextIdList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> WorkspaceAgenticContextIdList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkspaceAgenticContextIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> WorkspaceAgenticContextIdList:
    return [item for item in data if item is not None]
