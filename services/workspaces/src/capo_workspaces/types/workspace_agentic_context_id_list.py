"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceAgenticContextIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_id

WorkspaceAgenticContextIdList: TypeAlias = list[
    "capo_workspaces.types.agentic_context_id.AgenticContextId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkspaceAgenticContextIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WorkspaceAgenticContextIdList) -> list:
    return list(value)
