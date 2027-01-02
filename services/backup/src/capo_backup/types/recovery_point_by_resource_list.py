"""Generated from Smithy shape ``com.amazonaws.backup#RecoveryPointByResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.recovery_point_by_resource

RecoveryPointByResourceList: TypeAlias = list[
    "capo_backup.types.recovery_point_by_resource.RecoveryPointByResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecoveryPointByResourceList:
    import capo_backup.types.recovery_point_by_resource

    out: RecoveryPointByResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.recovery_point_by_resource._deserialize_json(item))
    return out
