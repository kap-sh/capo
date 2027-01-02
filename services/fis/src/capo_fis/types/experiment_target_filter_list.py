"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTargetFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_target_filter

ExperimentTargetFilterList: TypeAlias = list[
    "capo_fis.types.experiment_target_filter.ExperimentTargetFilter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExperimentTargetFilterList:
    import capo_fis.types.experiment_target_filter

    out: ExperimentTargetFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fis.types.experiment_target_filter._deserialize_json(item))
    return out
