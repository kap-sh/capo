"""Generated from Smithy shape ``com.amazonaws.iot#TargetViolationIdsForDetectMitigationActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.violation_id

TargetViolationIdsForDetectMitigationActions: TypeAlias = list[
    "capo_iot.types.violation_id.ViolationId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TargetViolationIdsForDetectMitigationActions) -> list:
    return list(value)


def _deserialize_json(data: list) -> TargetViolationIdsForDetectMitigationActions:
    return [item for item in data if item is not None]
