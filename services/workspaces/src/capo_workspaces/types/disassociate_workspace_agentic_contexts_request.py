"""Generated from Smithy shape ``com.amazonaws.workspaces#DisassociateWorkspaceAgenticContextsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_agentic_context_id_list
    import capo_workspaces.types.workspace_id


class DisassociateWorkspaceAgenticContextsRequest(TypedDict, closed=True):
    workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId"
    """<p>The identifier of the WorkSpace.</p>"""
    agentic_context_ids: "capo_workspaces.types.workspace_agentic_context_id_list.WorkspaceAgenticContextIdList"
    """<p>The identifiers of the contexts to disassociate.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateWorkspaceAgenticContextsRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    import capo_workspaces.types.workspace_agentic_context_id_list

    out["AgenticContextIds"] = (
        capo_workspaces.types.workspace_agentic_context_id_list._serialize_aws_json_1_1(
            value["agentic_context_ids"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisassociateWorkspaceAgenticContextsRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    import capo_workspaces.types.workspace_agentic_context_id_list

    out["AgenticContextIds"] = (
        capo_workspaces.types.workspace_agentic_context_id_list._serialize_cbor(
            value["agentic_context_ids"]
        )
    )
    return out
