"""Generated from Smithy shape ``com.amazonaws.backupexternal#DiskSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.list_disks_disk_summary

DiskSummaryList: TypeAlias = list[
    "capo_backup_external.types.list_disks_disk_summary.ListDisksDiskSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DiskSummaryList:
    import capo_backup_external.types.list_disks_disk_summary

    out: DiskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup_external.types.list_disks_disk_summary._deserialize_json(item)
        )
    return out
