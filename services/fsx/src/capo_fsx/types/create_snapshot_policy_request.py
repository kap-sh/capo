"""Generated from Smithy shape ``com.amazonaws.fsx#CreateSnapshotPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.file_system_id
    import capo_fsx.types.flag
    import capo_fsx.types.snapshot_policy_name
    import capo_fsx.types.snapshot_policy_schedule_list
    import capo_fsx.types.storage_virtual_machine_id
    import capo_fsx.types.tags


class CreateSnapshotPolicyRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    file_system_id: NotRequired["capo_fsx.types.file_system_id.FileSystemId"]
    """<p>Specifies the ID of the Amazon FSx for NetApp ONTAP file system on which to create the snapshot policy. You must specify either a <code>FileSystemId</code> or a <code>StorageVirtualMachineId</code>, but not both.</p>"""
    storage_virtual_machine_id: NotRequired[
        "capo_fsx.types.storage_virtual_machine_id.StorageVirtualMachineId"
    ]
    """<p>Specifies the ID of the SVM on which to create the snapshot policy. You must specify either a <code>FileSystemId</code> or a <code>StorageVirtualMachineId</code>, but not both.</p>"""
    name: NotRequired["capo_fsx.types.snapshot_policy_name.SnapshotPolicyName"]
    """<p>Specifies the name of the snapshot policy.</p>"""
    enabled: NotRequired["capo_fsx.types.flag.Flag"]
    """<p>Specifies whether the snapshot policy is enabled. This value defaults to <code>true</code>.</p>"""
    schedules: NotRequired[
        "capo_fsx.types.snapshot_policy_schedule_list.SnapshotPolicyScheduleList"
    ]
    """<p>Specifies the schedules on which ONTAP creates snapshots for the snapshot policy.</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateSnapshotPolicyRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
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
    if "tags" in value:
        import capo_fsx.types.tags

        out["Tags"] = capo_fsx.types.tags.serialize_aws_json_1_1(value["tags"])
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateSnapshotPolicyRequest:
    out: CreateSnapshotPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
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
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags.deserialize_aws_json_1_1(data["Tags"])
    return out
