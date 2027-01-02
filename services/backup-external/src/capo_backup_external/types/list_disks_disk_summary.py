"""Generated from Smithy shape ``com.amazonaws.backupexternal#ListDisksDiskSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_backup_external.types.disk_status
    import capo_backup_external.types.disk_type


class ListDisksDiskSummary(TypedDict, closed=True):
    disk_identifier: "str"
    """The identifier of the disk attached to the appliance node."""
    device_path: "str"
    """The device path of the disk on the appliance node."""
    size_in_bytes: "int"
    """The size of the disk, in bytes."""
    status: "capo_backup_external.types.disk_status.DiskStatus"
    """The association status of the disk."""
    associated_at: NotRequired["datetime.datetime"]
    """The date and time that the disk was associated with the appliance node."""
    disk_type: NotRequired["capo_backup_external.types.disk_type.DiskType"]
    """The type of storage provided by the disk."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDisksDiskSummary:
    out: ListDisksDiskSummary = {}  # type: ignore[typeddict-item]
    if data.get("DiskIdentifier") is not None:
        out["disk_identifier"] = data["DiskIdentifier"]
    else:
        out["disk_identifier"] = ""
    if data.get("DevicePath") is not None:
        out["device_path"] = data["DevicePath"]
    else:
        out["device_path"] = ""
    if data.get("SizeInBytes") is not None:
        out["size_in_bytes"] = data["SizeInBytes"]
    else:
        out["size_in_bytes"] = 0
    if data.get("Status") is not None:
        import capo_backup_external.types.disk_status

        out["status"] = capo_backup_external.types.disk_status._deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_backup_external.types.disk_status.DiskStatus", ""
        )
    if data.get("AssociatedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["associated_at"] = (
            capo_backup_external.types._prelude.timestamp._deserialize_json(
                data["AssociatedAt"]
            )
        )
    if data.get("DiskType") is not None:
        import capo_backup_external.types.disk_type

        out["disk_type"] = capo_backup_external.types.disk_type._deserialize_json(
            data["DiskType"]
        )
    return out
