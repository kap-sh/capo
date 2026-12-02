"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.file_system_id
    import capo_fsx.types.flag
    import capo_fsx.types.lifecycle_transition_reason
    import capo_fsx.types.resource_arn
    import capo_fsx.types.snapshot_policy_id
    import capo_fsx.types.snapshot_policy_lifecycle
    import capo_fsx.types.snapshot_policy_name
    import capo_fsx.types.snapshot_policy_schedule_list
    import capo_fsx.types.snapshot_policy_scope
    import capo_fsx.types.storage_virtual_machine_id
    import capo_fsx.types.tags
    import capo_fsx.types.uuid


class SnapshotPolicy(TypedDict, closed=True):
    resource_arn: NotRequired["capo_fsx.types.resource_arn.ResourceARN"]
    snapshot_policy_id: NotRequired[
        "capo_fsx.types.snapshot_policy_id.SnapshotPolicyId"
    ]
    """<p>The system-generated, unique ID of the snapshot policy.</p>"""
    file_system_id: NotRequired["capo_fsx.types.file_system_id.FileSystemId"]
    """<p>The globally unique ID of the file system, assigned by Amazon FSx.</p>"""
    storage_virtual_machine_id: NotRequired[
        "capo_fsx.types.storage_virtual_machine_id.StorageVirtualMachineId"
    ]
    """<p>The ID of the snapshot policy's storage virtual machine, if you created the snapshot policy on a storage virtual machine.</p>"""
    name: NotRequired["capo_fsx.types.snapshot_policy_name.SnapshotPolicyName"]
    """<p>The name of the snapshot policy.</p>"""
    enabled: NotRequired["capo_fsx.types.flag.Flag"]
    """<p>Specifies whether the snapshot policy is enabled. This value defaults to <code>true</code>.</p>"""
    schedules: NotRequired[
        "capo_fsx.types.snapshot_policy_schedule_list.SnapshotPolicyScheduleList"
    ]
    """<p>The schedules on which ONTAP creates snapshots for the snapshot policy.</p>"""
    scope: NotRequired["capo_fsx.types.snapshot_policy_scope.SnapshotPolicyScope"]
    """<p>The scope of the snapshot policy can be one of the following:</p> <ul> <li> <p> <code>FILESYSTEM</code> – The snapshot policy was created on the file system.</p> </li> <li> <p> <code>SVM</code> – The snapshot policy was created on an SVM.</p> </li> </ul>"""
    lifecycle: NotRequired[
        "capo_fsx.types.snapshot_policy_lifecycle.SnapshotPolicyLifecycle"
    ]
    """<p>The lifecycle status of the snapshot policy can be one of the following:</p> <ul> <li> <p> <code>CREATED</code> – The snapshot policy is fully available for use.</p> </li> <li> <p> <code>CREATING</code> – Amazon FSx is creating the snapshot policy.</p> </li> <li> <p> <code>DELETING</code> – Amazon FSx is deleting the snapshot policy.</p> </li> <li> <p> <code>FAILED</code> – Amazon FSx was unable to create the snapshot policy.</p> </li> </ul>"""
    uuid: NotRequired["capo_fsx.types.uuid.UUID"]
    """<p>The snapshot policy's universally unique identifier (UUID).</p>"""
    lifecycle_transition_reason: NotRequired[
        "capo_fsx.types.lifecycle_transition_reason.LifecycleTransitionReason"
    ]
    """<p>The reason why the snapshot policy lifecycle status changed.</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapshotPolicy) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "snapshot_policy_id" in value:
        out["SnapshotPolicyId"] = value["snapshot_policy_id"]
    if "file_system_id" in value:
        out["FileSystemId"] = value["file_system_id"]
    if "storage_virtual_machine_id" in value:
        out["StorageVirtualMachineId"] = value["storage_virtual_machine_id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "schedules" in value:
        import capo_fsx.types.snapshot_policy_schedule_list

        out["Schedules"] = (
            capo_fsx.types.snapshot_policy_schedule_list.serialize_aws_json_1_1(
                value["schedules"]
            )
        )
    if "scope" in value:
        import capo_fsx.types.snapshot_policy_scope

        out["Scope"] = capo_fsx.types.snapshot_policy_scope.serialize_aws_json_1_1(
            value["scope"]
        )
    if "lifecycle" in value:
        import capo_fsx.types.snapshot_policy_lifecycle

        out["Lifecycle"] = (
            capo_fsx.types.snapshot_policy_lifecycle.serialize_aws_json_1_1(
                value["lifecycle"]
            )
        )
    if "uuid" in value:
        out["UUID"] = value["uuid"]
    if "lifecycle_transition_reason" in value:
        import capo_fsx.types.lifecycle_transition_reason

        out["LifecycleTransitionReason"] = (
            capo_fsx.types.lifecycle_transition_reason.serialize_aws_json_1_1(
                value["lifecycle_transition_reason"]
            )
        )
    if "tags" in value:
        import capo_fsx.types.tags

        out["Tags"] = capo_fsx.types.tags.serialize_aws_json_1_1(value["tags"])
    return out


def deserialize_aws_json_1_1(data: dict) -> SnapshotPolicy:
    out: SnapshotPolicy = {}  # type: ignore[typeddict-item]
    if data.get("ResourceARN") is not None:
        out["resource_arn"] = data["ResourceARN"]
    if data.get("SnapshotPolicyId") is not None:
        out["snapshot_policy_id"] = data["SnapshotPolicyId"]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("StorageVirtualMachineId") is not None:
        out["storage_virtual_machine_id"] = data["StorageVirtualMachineId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("Schedules") is not None:
        import capo_fsx.types.snapshot_policy_schedule_list

        out["schedules"] = (
            capo_fsx.types.snapshot_policy_schedule_list.deserialize_aws_json_1_1(
                data["Schedules"]
            )
        )
    if data.get("Scope") is not None:
        import capo_fsx.types.snapshot_policy_scope

        out["scope"] = capo_fsx.types.snapshot_policy_scope.deserialize_aws_json_1_1(
            data["Scope"]
        )
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.snapshot_policy_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.snapshot_policy_lifecycle.deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    if data.get("UUID") is not None:
        out["uuid"] = data["UUID"]
    if data.get("LifecycleTransitionReason") is not None:
        import capo_fsx.types.lifecycle_transition_reason

        out["lifecycle_transition_reason"] = (
            capo_fsx.types.lifecycle_transition_reason.deserialize_aws_json_1_1(
                data["LifecycleTransitionReason"]
            )
        )
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags.deserialize_aws_json_1_1(data["Tags"])
    return out
