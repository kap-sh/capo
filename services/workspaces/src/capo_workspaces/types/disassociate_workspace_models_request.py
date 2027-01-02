"""Generated from Smithy shape ``com.amazonaws.workspaces#DisassociateWorkspaceModelsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_id
    import capo_workspaces.types.workspace_model_id_list


class DisassociateWorkspaceModelsRequest(TypedDict, closed=True):
    workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId"
    """<p>The identifier of the WorkSpace.</p>"""
    model_ids: "capo_workspaces.types.workspace_model_id_list.WorkspaceModelIdList"
    """<p>The identifiers of the models to disassociate.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateWorkspaceModelsRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    import capo_workspaces.types.workspace_model_id_list

    out["ModelIds"] = (
        capo_workspaces.types.workspace_model_id_list._serialize_aws_json_1_1(
            value["model_ids"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisassociateWorkspaceModelsRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    import capo_workspaces.types.workspace_model_id_list

    out["ModelIds"] = capo_workspaces.types.workspace_model_id_list._serialize_cbor(
        value["model_ids"]
    )
    return out
