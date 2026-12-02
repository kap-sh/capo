"""Generated from Smithy shape ``com.amazonaws.fsx#CreateSnapmirrorPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.file_system_id
    import capo_fsx.types.flag
    import capo_fsx.types.snapmirror_policy_name
    import capo_fsx.types.snapmirror_policy_retention_rules
    import capo_fsx.types.snapmirror_policy_snapshot_copy_mode
    import capo_fsx.types.snapmirror_transfer_schedule_name
    import capo_fsx.types.storage_virtual_machine_id
    import capo_fsx.types.tags
    import capo_fsx.types.throttle_in_kbps


class CreateSnapmirrorPolicyRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    file_system_id: NotRequired["capo_fsx.types.file_system_id.FileSystemId"]
    """<p>Specifies the ID of the Amazon FSx for NetApp ONTAP file system on which to create the SnapMirror policy. You must specify either a <code>FileSystemId</code> or a <code>StorageVirtualMachineId</code>, but not both.</p>"""
    storage_virtual_machine_id: NotRequired[
        "capo_fsx.types.storage_virtual_machine_id.StorageVirtualMachineId"
    ]
    """<p>Specifies the ID of the SVM on which to create the SnapMirror policy. You must specify either a <code>FileSystemId</code> or a <code>StorageVirtualMachineId</code>, but not both.</p>"""
    name: NotRequired["capo_fsx.types.snapmirror_policy_name.SnapmirrorPolicyName"]
    """<p>Specifies the name of the SnapMirror policy.</p>"""
    snapshot_copy_mode: NotRequired[
        "capo_fsx.types.snapmirror_policy_snapshot_copy_mode.SnapmirrorPolicySnapshotCopyMode"
    ]
    """<p>Specifies which snapshots SnapMirror transfers to the destination volume:</p> <ul> <li> <p> <code>COPY_ALL_SOURCE_SNAPSHOTS</code> – SnapMirror copies all snapshots of the source volume to the destination volume on a transfer. You can't specify <code>RetentionRules</code> along with this property.</p> </li> <li> <p> <code>COPY_LATEST_SOURCE_SNAPSHOT</code> – SnapMirror copies the latest snapshot of the source volume to the destination volume on a transfer. You can't specify <code>RetentionRules</code> along with this property.</p> </li> <li> <p> <code>NO_CREATE_SNAPSHOT_ON_SOURCE</code> – SnapMirror doesn't create a snapshot on the source volume at beginning of an update or resync operation. You must specify <code>RetentionRules</code> along with this property.</p> </li> </ul> <p>If you don't specify a <code>SnapshotCopyMode</code>, SnapMirror creates a new snapshot of the source volume and copies it, along with any snapshots that match <code>RetentionRules</code>, to the destination volume on a transfer. <code>RetentionRules</code> is optional.</p>"""
    retention_rules: NotRequired[
        "capo_fsx.types.snapmirror_policy_retention_rules.SnapmirrorPolicyRetentionRules"
    ]
    """<p>Specifies the rules that determine which snapshots SnapMirror retains on the destination volume, based on their SnapMirror labels.</p>"""
    transfer_schedule: NotRequired[
        "capo_fsx.types.snapmirror_transfer_schedule_name.SnapmirrorTransferScheduleName"
    ]
    """<p>Specifies the name of the ONTAP schedule that determines when SnapMirror transfers data.</p>"""
    network_compression_enabled: NotRequired["capo_fsx.types.flag.Flag"]
    """<p>Specifies whether SnapMirror compresses data when it transfers the data over the network. This value defaults to <code>false</code>.</p>"""
    throttle_in_kbps: NotRequired["capo_fsx.types.throttle_in_kbps.ThrottleInKbps"]
    """<p>Specifies the maximum bandwidth, in kilobytes per second (KBps), that SnapMirror uses to transfer data. A value of <code>0</code> means that the bandwidth is unlimited.</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateSnapmirrorPolicyRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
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
    if "tags" in value:
        import capo_fsx.types.tags

        out["Tags"] = capo_fsx.types.tags.serialize_aws_json_1_1(value["tags"])
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateSnapmirrorPolicyRequest:
    out: CreateSnapmirrorPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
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
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags.deserialize_aws_json_1_1(data["Tags"])
    return out
