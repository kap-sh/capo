"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#WorkspaceInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_instances.types.ec2_managed_instance
    import capo_workspaces_instances.types.provision_state_enum
    import capo_workspaces_instances.types.workspace_instance_id


class WorkspaceInstance(TypedDict, closed=True):
    provision_state: NotRequired[
        "capo_workspaces_instances.types.provision_state_enum.ProvisionStateEnum"
    ]
    """<p>Current provisioning state of the WorkSpace Instance.</p>"""
    workspace_instance_id: NotRequired[
        "capo_workspaces_instances.types.workspace_instance_id.WorkspaceInstanceId"
    ]
    """<p>Unique identifier for the WorkSpace Instance.</p>"""
    ec2_managed_instance: NotRequired[
        "capo_workspaces_instances.types.ec2_managed_instance.EC2ManagedInstance"
    ]
    """<p>Details of the associated EC2 managed instance.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> WorkspaceInstance:
    out: WorkspaceInstance = {}  # type: ignore[typeddict-item]
    if data.get("ProvisionState") is not None:
        import capo_workspaces_instances.types.provision_state_enum

        out["provision_state"] = (
            capo_workspaces_instances.types.provision_state_enum._deserialize_aws_json_1_0(
                data["ProvisionState"]
            )
        )
    if data.get("WorkspaceInstanceId") is not None:
        out["workspace_instance_id"] = data["WorkspaceInstanceId"]
    if data.get("EC2ManagedInstance") is not None:
        import capo_workspaces_instances.types.ec2_managed_instance

        out["ec2_managed_instance"] = (
            capo_workspaces_instances.types.ec2_managed_instance._deserialize_aws_json_1_0(
                data["EC2ManagedInstance"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> WorkspaceInstance:
    out: WorkspaceInstance = {}  # type: ignore[typeddict-item]
    if data.get("ProvisionState") is not None:
        import capo_workspaces_instances.types.provision_state_enum

        out["provision_state"] = (
            capo_workspaces_instances.types.provision_state_enum._deserialize_cbor(
                data["ProvisionState"]
            )
        )
    if data.get("WorkspaceInstanceId") is not None:
        out["workspace_instance_id"] = data["WorkspaceInstanceId"]
    if data.get("EC2ManagedInstance") is not None:
        import capo_workspaces_instances.types.ec2_managed_instance

        out["ec2_managed_instance"] = (
            capo_workspaces_instances.types.ec2_managed_instance._deserialize_cbor(
                data["EC2ManagedInstance"]
            )
        )
    return out
