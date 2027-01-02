"""Generated from Smithy shape ``com.amazonaws.workspaces#ImportCustomWorkspaceImageResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.custom_workspace_image_import_state
    import capo_workspaces.types.workspace_image_id


class ImportCustomWorkspaceImageResult(TypedDict, closed=True):
    image_id: NotRequired["capo_workspaces.types.workspace_image_id.WorkspaceImageId"]
    """<p>The identifier of the WorkSpace image.</p>"""
    state: NotRequired[
        "capo_workspaces.types.custom_workspace_image_import_state.CustomWorkspaceImageImportState"
    ]
    """<p>The state of the WorkSpace image.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImportCustomWorkspaceImageResult:
    out: ImportCustomWorkspaceImageResult = {}  # type: ignore[typeddict-item]
    if data.get("ImageId") is not None:
        out["image_id"] = data["ImageId"]
    if data.get("State") is not None:
        import capo_workspaces.types.custom_workspace_image_import_state

        out["state"] = (
            capo_workspaces.types.custom_workspace_image_import_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ImportCustomWorkspaceImageResult:
    out: ImportCustomWorkspaceImageResult = {}  # type: ignore[typeddict-item]
    if data.get("ImageId") is not None:
        out["image_id"] = data["ImageId"]
    if data.get("State") is not None:
        import capo_workspaces.types.custom_workspace_image_import_state

        out["state"] = (
            capo_workspaces.types.custom_workspace_image_import_state._deserialize_cbor(
                data["State"]
            )
        )
    return out
