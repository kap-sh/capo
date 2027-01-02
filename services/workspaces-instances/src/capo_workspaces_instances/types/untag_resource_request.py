"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_instances.types.tag_key_list
    import capo_workspaces_instances.types.workspace_instance_id


class UntagResourceRequest(TypedDict, closed=True):
    workspace_instance_id: (
        "capo_workspaces_instances.types.workspace_instance_id.WorkspaceInstanceId"
    )
    """<p>Unique identifier of the WorkSpace Instance to untag.</p>"""
    tag_keys: "capo_workspaces_instances.types.tag_key_list.TagKeyList"
    """<p>Keys of tags to be removed.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["WorkspaceInstanceId"] = value["workspace_instance_id"]
    import capo_workspaces_instances.types.tag_key_list

    out["TagKeys"] = (
        capo_workspaces_instances.types.tag_key_list._serialize_aws_json_1_0(
            value["tag_keys"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["WorkspaceInstanceId"] = value["workspace_instance_id"]
    import capo_workspaces_instances.types.tag_key_list

    out["TagKeys"] = capo_workspaces_instances.types.tag_key_list._serialize_cbor(
        value["tag_keys"]
    )
    return out
