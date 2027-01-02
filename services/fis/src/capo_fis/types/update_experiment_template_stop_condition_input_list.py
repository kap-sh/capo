"""Generated from Smithy shape ``com.amazonaws.fis#UpdateExperimentTemplateStopConditionInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.update_experiment_template_stop_condition_input

UpdateExperimentTemplateStopConditionInputList: TypeAlias = list[
    "capo_fis.types.update_experiment_template_stop_condition_input.UpdateExperimentTemplateStopConditionInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateExperimentTemplateStopConditionInputList) -> list:
    import capo_fis.types.update_experiment_template_stop_condition_input

    out: list = []
    for item in value:
        out.append(
            capo_fis.types.update_experiment_template_stop_condition_input._serialize_json(
                item
            )
        )
    return out
