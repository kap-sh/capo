"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentStopConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_stop_condition

ExperimentStopConditionList: TypeAlias = list[
    "capo_fis.types.experiment_stop_condition.ExperimentStopCondition"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ExperimentStopConditionList:
    import capo_fis.types.experiment_stop_condition

    out: ExperimentStopConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fis.types.experiment_stop_condition.deserialize_json(item))
    return out
