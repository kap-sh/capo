"""Generated from Smithy shape ``com.amazonaws.backup#IndexedRecoveryPointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.indexed_recovery_point

IndexedRecoveryPointList: TypeAlias = list[
    "capo_backup.types.indexed_recovery_point.IndexedRecoveryPoint"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> IndexedRecoveryPointList:
    import capo_backup.types.indexed_recovery_point

    out: IndexedRecoveryPointList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.indexed_recovery_point.deserialize_json(item))
    return out
