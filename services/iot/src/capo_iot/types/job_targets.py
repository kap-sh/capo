"""Generated from Smithy shape ``com.amazonaws.iot#JobTargets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.target_arn

JobTargets: TypeAlias = list["capo_iot.types.target_arn.TargetArn"]


# --- restJson1 ser/de ---
def _serialize_json(value: JobTargets) -> list:
    return list(value)


def _deserialize_json(data: list) -> JobTargets:
    return [item for item in data if item is not None]
