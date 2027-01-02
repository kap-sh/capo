"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#AssessmentTargetValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.string

AssessmentTargetValues: TypeAlias = list[
    "capo_migrationhubstrategy.types.string.String"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssessmentTargetValues) -> list:
    return list(value)


def _deserialize_json(data: list) -> AssessmentTargetValues:
    return [item for item in data if item is not None]
