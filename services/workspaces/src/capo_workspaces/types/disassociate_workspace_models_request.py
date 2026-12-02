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
def serialize_aws_json_1_1(value: DisassociateWorkspaceModelsRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    import capo_workspaces.types.workspace_model_id_list

    out["ModelIds"] = (
        capo_workspaces.types.workspace_model_id_list.serialize_aws_json_1_1(
            value["model_ids"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> DisassociateWorkspaceModelsRequest:
    out: DisassociateWorkspaceModelsRequest = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("ModelIds") is not None:
        import capo_workspaces.types.workspace_model_id_list

        out["model_ids"] = (
            capo_workspaces.types.workspace_model_id_list.deserialize_aws_json_1_1(
                data["ModelIds"]
            )
        )
    else:
        out["model_ids"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DisassociateWorkspaceModelsRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    import capo_workspaces.types.workspace_model_id_list

    out["ModelIds"] = capo_workspaces.types.workspace_model_id_list.serialize_cbor(
        value["model_ids"]
    )
    return out


def deserialize_cbor(data: dict) -> DisassociateWorkspaceModelsRequest:
    out: DisassociateWorkspaceModelsRequest = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("ModelIds") is not None:
        import capo_workspaces.types.workspace_model_id_list

        out["model_ids"] = (
            capo_workspaces.types.workspace_model_id_list.deserialize_cbor(
                data["ModelIds"]
            )
        )
    else:
        out["model_ids"] = []
    return out
