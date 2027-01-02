"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentActionMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_action
    import capo_fis.types.experiment_action_name

ExperimentActionMap: TypeAlias = dict[
    "capo_fis.types.experiment_action_name.ExperimentActionName",
    "capo_fis.types.experiment_action.ExperimentAction",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentActionMap:
    out: ExperimentActionMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_fis.types.experiment_action

        out[key] = capo_fis.types.experiment_action._deserialize_json(value)
    return out
