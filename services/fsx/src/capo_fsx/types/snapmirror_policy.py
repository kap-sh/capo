"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.file_system_id
    import capo_fsx.types.flag
    import capo_fsx.types.lifecycle_transition_reason
    import capo_fsx.types.resource_arn
    import capo_fsx.types.snapmirror_policy_id
    import capo_fsx.types.snapmirror_policy_lifecycle
    import capo_fsx.types.snapmirror_policy_name
    import capo_fsx.types.snapmirror_policy_retention_rules
    import capo_fsx.types.snapmirror_policy_scope
    import capo_fsx.types.snapmirror_policy_snapshot_copy_mode
    import capo_fsx.types.snapmirror_transfer_schedule_name
    import capo_fsx.types.storage_virtual_machine_id
    import capo_fsx.types.tags
    import capo_fsx.types.throttle_in_kbps
    import capo_fsx.types.uuid


class SnapmirrorPolicy(TypedDict, closed=True):
    resource_arn: NotRequired["capo_fsx.types.resource_arn.ResourceARN"]
    snapmirror_policy_id: NotRequired[
        "capo_fsx.types.snapmirror_policy_id.SnapmirrorPolicyId"
    ]
    """<p>The system-generated, unique ID of the SnapMirror policy.</p>"""
    file_system_id: NotRequired["capo_fsx.types.file_system_id.FileSystemId"]
    """<p>The globally unique ID of the file system, assigned by Amazon FSx.</p>"""
    storage_virtual_machine_id: NotRequired[
        "capo_fsx.types.storage_virtual_machine_id.StorageVirtualMachineId"
    ]
    """<p>The ID of the SnapMirror policy's storage virtual machine, if you created the SnapMirror policy on a storage virtual machine.</p>"""
    name: NotRequired["capo_fsx.types.snapmirror_policy_name.SnapmirrorPolicyName"]
    """<p>The name of the SnapMirror policy.</p>"""
    snapshot_copy_mode: NotRequired[
        "capo_fsx.types.snapmirror_policy_snapshot_copy_mode.SnapmirrorPolicySnapshotCopyMode"
    ]
    """<p>The snapshot copy mode of the SnapMirror policy, which determines which snapshots SnapMirror transfers to the destination volume.</p>"""
    retention_rules: NotRequired[
        "capo_fsx.types.snapmirror_policy_retention_rules.SnapmirrorPolicyRetentionRules"
    ]
    """<p>The rules that determine which snapshots SnapMirror retains on the destination volume.</p>"""
    transfer_schedule: NotRequired[
        "capo_fsx.types.snapmirror_transfer_schedule_name.SnapmirrorTransferScheduleName"
    ]
    """<p>The name of the ONTAP schedule that determines when SnapMirror transfers data.</p>"""
    network_compression_enabled: NotRequired["capo_fsx.types.flag.Flag"]
    """<p>Specifies whether SnapMirror compresses data when it transfers the data over the network. This value defaults to <code>false</code>.</p>"""
    throttle_in_kbps: NotRequired["capo_fsx.types.throttle_in_kbps.ThrottleInKbps"]
    """<p>The maximum bandwidth, in kilobytes per second (KBps), that SnapMirror uses to transfer data. A value of <code>0</code> means that the bandwidth is unlimited.</p>"""
    scope: NotRequired["capo_fsx.types.snapmirror_policy_scope.SnapmirrorPolicyScope"]
    """<p>The scope of the SnapMirror policy can be one of the following:</p> <ul> <li> <p> <code>FILESYSTEM</code> – The SnapMirror policy was created on the file system.</p> </li> <li> <p> <code>SVM</code> – The SnapMirror policy was created on an SVM.</p> </li> </ul>"""
    lifecycle: NotRequired[
        "capo_fsx.types.snapmirror_policy_lifecycle.SnapmirrorPolicyLifecycle"
    ]
    """<p>The lifecycle status of the SnapMirror policy can be one of the following:</p> <ul> <li> <p> <code>CREATED</code> – The SnapMirror policy is fully available for use.</p> </li> <li> <p> <code>CREATING</code> – Amazon FSx is creating the SnapMirror policy.</p> </li> <li> <p> <code>DELETING</code> – Amazon FSx is deleting the SnapMirror policy.</p> </li> <li> <p> <code>FAILED</code> – Amazon FSx was unable to create the SnapMirror policy.</p> </li> </ul>"""
    uuid: NotRequired["capo_fsx.types.uuid.UUID"]
    """<p>The SnapMirror policy's universally unique identifier (UUID).</p>"""
    lifecycle_transition_reason: NotRequired[
        "capo_fsx.types.lifecycle_transition_reason.LifecycleTransitionReason"
    ]
    """<p>The reason why the SnapMirror policy lifecycle status changed.</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorPolicy) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "snapmirror_policy_id" in value:
        out["SnapmirrorPolicyId"] = value["snapmirror_policy_id"]
    if "file_system_id" in value:
        out["FileSystemId"] = value["file_system_id"]
    if "storage_virtual_machine_id" in value:
        out["StorageVirtualMachineId"] = value["storage_virtual_machine_id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "snapshot_copy_mode" in value:
        import capo_fsx.types.snapmirror_policy_snapshot_copy_mode

        out["SnapshotCopyMode"] = (
            capo_fsx.types.snapmirror_policy_snapshot_copy_mode.serialize_aws_json_1_1(
                value["snapshot_copy_mode"]
            )
        )
    if "retention_rules" in value:
        import capo_fsx.types.snapmirror_policy_retention_rules

        out["RetentionRules"] = (
            capo_fsx.types.snapmirror_policy_retention_rules.serialize_aws_json_1_1(
                value["retention_rules"]
            )
        )
    if "transfer_schedule" in value:
        out["TransferSchedule"] = value["transfer_schedule"]
    if "network_compression_enabled" in value:
        out["NetworkCompressionEnabled"] = value["network_compression_enabled"]
    if "throttle_in_kbps" in value:
        out["ThrottleInKbps"] = value["throttle_in_kbps"]
    if "scope" in value:
        import capo_fsx.types.snapmirror_policy_scope

        out["Scope"] = capo_fsx.types.snapmirror_policy_scope.serialize_aws_json_1_1(
            value["scope"]
        )
    if "lifecycle" in value:
        import capo_fsx.types.snapmirror_policy_lifecycle

        out["Lifecycle"] = (
            capo_fsx.types.snapmirror_policy_lifecycle.serialize_aws_json_1_1(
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


def deserialize_aws_json_1_1(data: dict) -> SnapmirrorPolicy:
    out: SnapmirrorPolicy = {}  # type: ignore[typeddict-item]
    if data.get("ResourceARN") is not None:
        out["resource_arn"] = data["ResourceARN"]
    if data.get("SnapmirrorPolicyId") is not None:
        out["snapmirror_policy_id"] = data["SnapmirrorPolicyId"]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("StorageVirtualMachineId") is not None:
        out["storage_virtual_machine_id"] = data["StorageVirtualMachineId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("SnapshotCopyMode") is not None:
        import capo_fsx.types.snapmirror_policy_snapshot_copy_mode

        out["snapshot_copy_mode"] = (
            capo_fsx.types.snapmirror_policy_snapshot_copy_mode.deserialize_aws_json_1_1(
                data["SnapshotCopyMode"]
            )
        )
    if data.get("RetentionRules") is not None:
        import capo_fsx.types.snapmirror_policy_retention_rules

        out["retention_rules"] = (
            capo_fsx.types.snapmirror_policy_retention_rules.deserialize_aws_json_1_1(
                data["RetentionRules"]
            )
        )
    if data.get("TransferSchedule") is not None:
        out["transfer_schedule"] = data["TransferSchedule"]
    if data.get("NetworkCompressionEnabled") is not None:
        out["network_compression_enabled"] = data["NetworkCompressionEnabled"]
    if data.get("ThrottleInKbps") is not None:
        out["throttle_in_kbps"] = data["ThrottleInKbps"]
    if data.get("Scope") is not None:
        import capo_fsx.types.snapmirror_policy_scope

        out["scope"] = capo_fsx.types.snapmirror_policy_scope.deserialize_aws_json_1_1(
            data["Scope"]
        )
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.snapmirror_policy_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.snapmirror_policy_lifecycle.deserialize_aws_json_1_1(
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
