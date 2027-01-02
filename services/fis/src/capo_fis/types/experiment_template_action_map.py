"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateActionMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_action
    import capo_fis.types.experiment_template_action_name

ExperimentTemplateActionMap: TypeAlias = dict[
    "capo_fis.types.experiment_template_action_name.ExperimentTemplateActionName",
    "capo_fis.types.experiment_template_action.ExperimentTemplateAction",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentTemplateActionMap:
    out: ExperimentTemplateActionMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_fis.types.experiment_template_action

        out[key] = capo_fis.types.experiment_template_action._deserialize_json(value)
    return out
