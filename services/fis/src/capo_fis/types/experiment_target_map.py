"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTargetMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_target
    import capo_fis.types.experiment_target_name

ExperimentTargetMap: TypeAlias = dict[
    "capo_fis.types.experiment_target_name.ExperimentTargetName",
    "capo_fis.types.experiment_target.ExperimentTarget",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentTargetMap:
    out: ExperimentTargetMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_fis.types.experiment_target

        out[key] = capo_fis.types.experiment_target._deserialize_json(value)
    return out
