"""Generated from Smithy shape ``com.amazonaws.backupexternal#DiskSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.list_disks_disk_summary

DiskSummaryList: TypeAlias = list[
    "capo_backup_external.types.list_disks_disk_summary.ListDisksDiskSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: DiskSummaryList) -> list:
    import capo_backup_external.types.list_disks_disk_summary

    out: list = []
    for item in value:
        out.append(
            capo_backup_external.types.list_disks_disk_summary.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> DiskSummaryList:
    import capo_backup_external.types.list_disks_disk_summary

    out: DiskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup_external.types.list_disks_disk_summary.deserialize_json(item)
        )
    return out
