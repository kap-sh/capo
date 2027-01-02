"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentActionTargetMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_action_target_name
    import capo_fis.types.experiment_target_name

ExperimentActionTargetMap: TypeAlias = dict[
    "capo_fis.types.experiment_action_target_name.ExperimentActionTargetName",
    "capo_fis.types.experiment_target_name.ExperimentTargetName",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentActionTargetMap:
    out: ExperimentActionTargetMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
