"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceAgenticConnectorIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_id

WorkspaceAgenticConnectorIdList: TypeAlias = list[
    "capo_workspaces.types.agentic_connector_id.AgenticConnectorId"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceAgenticConnectorIdList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> WorkspaceAgenticConnectorIdList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkspaceAgenticConnectorIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> WorkspaceAgenticConnectorIdList:
    return [item for item in data if item is not None]
