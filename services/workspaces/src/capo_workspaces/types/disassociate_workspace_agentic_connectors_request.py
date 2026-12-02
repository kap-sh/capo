"""Generated from Smithy shape ``com.amazonaws.workspaces#DisassociateWorkspaceAgenticConnectorsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_agentic_connector_id_list
    import capo_workspaces.types.workspace_id


class DisassociateWorkspaceAgenticConnectorsRequest(TypedDict, closed=True):
    workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId"
    """<p>The identifier of the WorkSpace.</p>"""
    agentic_connector_ids: "capo_workspaces.types.workspace_agentic_connector_id_list.WorkspaceAgenticConnectorIdList"
    """<p>The identifiers of the connectors to disassociate.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(
    value: DisassociateWorkspaceAgenticConnectorsRequest,
) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    import capo_workspaces.types.workspace_agentic_connector_id_list

    out["AgenticConnectorIds"] = (
        capo_workspaces.types.workspace_agentic_connector_id_list.serialize_aws_json_1_1(
            value["agentic_connector_ids"]
        )
    )
    return out


def deserialize_aws_json_1_1(
    data: dict,
) -> DisassociateWorkspaceAgenticConnectorsRequest:
    out: DisassociateWorkspaceAgenticConnectorsRequest = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("AgenticConnectorIds") is not None:
        import capo_workspaces.types.workspace_agentic_connector_id_list

        out["agentic_connector_ids"] = (
            capo_workspaces.types.workspace_agentic_connector_id_list.deserialize_aws_json_1_1(
                data["AgenticConnectorIds"]
            )
        )
    else:
        out["agentic_connector_ids"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DisassociateWorkspaceAgenticConnectorsRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    import capo_workspaces.types.workspace_agentic_connector_id_list

    out["AgenticConnectorIds"] = (
        capo_workspaces.types.workspace_agentic_connector_id_list.serialize_cbor(
            value["agentic_connector_ids"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> DisassociateWorkspaceAgenticConnectorsRequest:
    out: DisassociateWorkspaceAgenticConnectorsRequest = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("AgenticConnectorIds") is not None:
        import capo_workspaces.types.workspace_agentic_connector_id_list

        out["agentic_connector_ids"] = (
            capo_workspaces.types.workspace_agentic_connector_id_list.deserialize_cbor(
                data["AgenticConnectorIds"]
            )
        )
    else:
        out["agentic_connector_ids"] = []
    return out
