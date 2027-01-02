"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTargetParameterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_target_parameter_name
    import capo_fis.types.experiment_target_parameter_value

ExperimentTargetParameterMap: TypeAlias = dict[
    "capo_fis.types.experiment_target_parameter_name.ExperimentTargetParameterName",
    "capo_fis.types.experiment_target_parameter_value.ExperimentTargetParameterValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentTargetParameterMap:
    out: ExperimentTargetParameterMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
