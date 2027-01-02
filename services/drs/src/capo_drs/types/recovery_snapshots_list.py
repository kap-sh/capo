"""Generated from Smithy shape ``com.amazonaws.drs#RecoverySnapshotsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.recovery_snapshot

RecoverySnapshotsList: TypeAlias = list[
    "capo_drs.types.recovery_snapshot.RecoverySnapshot"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecoverySnapshotsList:
    import capo_drs.types.recovery_snapshot

    out: RecoverySnapshotsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.recovery_snapshot._deserialize_json(item))
    return out
