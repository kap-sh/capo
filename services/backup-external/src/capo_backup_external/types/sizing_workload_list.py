"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingWorkloadList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_workload

SizingWorkloadList: TypeAlias = list[
    "capo_backup_external.types.sizing_workload.SizingWorkload"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SizingWorkloadList) -> list:
    import capo_backup_external.types.sizing_workload

    out: list = []
    for item in value:
        out.append(capo_backup_external.types.sizing_workload._serialize_json(item))
    return out
