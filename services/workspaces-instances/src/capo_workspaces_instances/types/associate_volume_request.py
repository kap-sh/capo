"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#AssociateVolumeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_instances.types.device_name
    import capo_workspaces_instances.types.volume_id
    import capo_workspaces_instances.types.workspace_instance_id


class AssociateVolumeRequest(TypedDict, closed=True):
    workspace_instance_id: (
        "capo_workspaces_instances.types.workspace_instance_id.WorkspaceInstanceId"
    )
    """<p>WorkSpace Instance to attach volume to.</p>"""
    volume_id: "capo_workspaces_instances.types.volume_id.VolumeId"
    """<p>Volume to be attached.</p>"""
    device: "capo_workspaces_instances.types.device_name.DeviceName"
    """<p>Device path for volume attachment.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AssociateVolumeRequest) -> dict:
    out: dict = {}
    out["WorkspaceInstanceId"] = value["workspace_instance_id"]
    out["VolumeId"] = value["volume_id"]
    out["Device"] = value["device"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssociateVolumeRequest) -> dict:
    out: dict = {}
    out["WorkspaceInstanceId"] = value["workspace_instance_id"]
    out["VolumeId"] = value["volume_id"]
    out["Device"] = value["device"]
    return out
