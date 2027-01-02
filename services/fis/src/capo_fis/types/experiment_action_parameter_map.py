"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentActionParameterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_action_parameter
    import capo_fis.types.experiment_action_parameter_name

ExperimentActionParameterMap: TypeAlias = dict[
    "capo_fis.types.experiment_action_parameter_name.ExperimentActionParameterName",
    "capo_fis.types.experiment_action_parameter.ExperimentActionParameter",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentActionParameterMap:
    out: ExperimentActionParameterMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
