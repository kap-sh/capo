"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceAgenticConnectorIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_id

WorkspaceAgenticConnectorIdList: TypeAlias = list[
    "capo_workspaces.types.agentic_connector_id.AgenticConnectorId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkspaceAgenticConnectorIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WorkspaceAgenticConnectorIdList) -> list:
    return list(value)
