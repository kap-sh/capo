"""Generated from Smithy shape ``com.amazonaws.backup#RecoveryPointsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.recovery_point_member

RecoveryPointsList: TypeAlias = list[
    "capo_backup.types.recovery_point_member.RecoveryPointMember"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecoveryPointsList:
    import capo_backup.types.recovery_point_member

    out: RecoveryPointsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.recovery_point_member._deserialize_json(item))
    return out
