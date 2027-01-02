"""Generated from Smithy shape ``com.amazonaws.backupsearch#RecoveryPointArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backupsearch.types.recovery_point

RecoveryPointArnList: TypeAlias = list[
    "capo_backupsearch.types.recovery_point.RecoveryPoint"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecoveryPointArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RecoveryPointArnList:
    return [item for item in data if item is not None]
