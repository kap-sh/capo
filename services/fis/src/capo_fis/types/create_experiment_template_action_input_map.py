"""Generated from Smithy shape ``com.amazonaws.fis#CreateExperimentTemplateActionInputMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.create_experiment_template_action_input
    import capo_fis.types.experiment_template_action_name

CreateExperimentTemplateActionInputMap: TypeAlias = dict[
    "capo_fis.types.experiment_template_action_name.ExperimentTemplateActionName",
    "capo_fis.types.create_experiment_template_action_input.CreateExperimentTemplateActionInput",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: CreateExperimentTemplateActionInputMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_fis.types.create_experiment_template_action_input

        out[key] = (
            capo_fis.types.create_experiment_template_action_input._serialize_json(
                value
            )
        )
    return out
