"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceAgenticConnectorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_agentic_connector

WorkspaceAgenticConnectorList: TypeAlias = list[
    "capo_workspaces.types.workspace_agentic_connector.WorkspaceAgenticConnector"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceAgenticConnectorList) -> list:
    import capo_workspaces.types.workspace_agentic_connector

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.workspace_agentic_connector.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> WorkspaceAgenticConnectorList:
    import capo_workspaces.types.workspace_agentic_connector

    out: WorkspaceAgenticConnectorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_agentic_connector.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkspaceAgenticConnectorList) -> list:
    import capo_workspaces.types.workspace_agentic_connector

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.workspace_agentic_connector.serialize_cbor(item)
        )
    return out


def deserialize_cbor(data: list) -> WorkspaceAgenticConnectorList:
    import capo_workspaces.types.workspace_agentic_connector

    out: WorkspaceAgenticConnectorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_agentic_connector.deserialize_cbor(item)
        )
    return out
