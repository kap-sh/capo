"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingWorkloadList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.sizing_workload

SizingWorkloadList: TypeAlias = list[
    "capo_backup_external.types.sizing_workload.SizingWorkload"
]


# --- restJson1 ser/de ---
def serialize_json(value: SizingWorkloadList) -> list:
    import capo_backup_external.types.sizing_workload

    out: list = []
    for item in value:
        out.append(capo_backup_external.types.sizing_workload.serialize_json(item))
    return out


def deserialize_json(data: list) -> SizingWorkloadList:
    import capo_backup_external.types.sizing_workload

    out: SizingWorkloadList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup_external.types.sizing_workload.deserialize_json(item))
    return out
