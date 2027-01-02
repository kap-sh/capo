"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTargetFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_target_filter_value

ExperimentTargetFilterValues: TypeAlias = list[
    "capo_fis.types.experiment_target_filter_value.ExperimentTargetFilterValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExperimentTargetFilterValues:
    return [item for item in data if item is not None]
