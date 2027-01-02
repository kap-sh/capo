"""Generated from Smithy shape ``com.amazonaws.workspaces#ModifyWorkspaceCreationPropertiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.directory_id
    import capo_workspaces.types.workspace_creation_properties


class ModifyWorkspaceCreationPropertiesRequest(TypedDict, closed=True):
    resource_id: "capo_workspaces.types.directory_id.DirectoryId"
    """<p>The identifier of the directory.</p>"""
    workspace_creation_properties: "capo_workspaces.types.workspace_creation_properties.WorkspaceCreationProperties"
    """<p>The default properties for creating WorkSpaces.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModifyWorkspaceCreationPropertiesRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_workspaces.types.workspace_creation_properties

    out["WorkspaceCreationProperties"] = (
        capo_workspaces.types.workspace_creation_properties._serialize_aws_json_1_1(
            value["workspace_creation_properties"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ModifyWorkspaceCreationPropertiesRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_workspaces.types.workspace_creation_properties

    out["WorkspaceCreationProperties"] = (
        capo_workspaces.types.workspace_creation_properties._serialize_cbor(
            value["workspace_creation_properties"]
        )
    )
    return out
