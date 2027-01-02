"""Generated from Smithy shape ``com.amazonaws.fis#CreateExperimentTemplateTargetInputMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.create_experiment_template_target_input
    import capo_fis.types.experiment_template_target_name

CreateExperimentTemplateTargetInputMap: TypeAlias = dict[
    "capo_fis.types.experiment_template_target_name.ExperimentTemplateTargetName",
    "capo_fis.types.create_experiment_template_target_input.CreateExperimentTemplateTargetInput",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: CreateExperimentTemplateTargetInputMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_fis.types.create_experiment_template_target_input

        out[key] = (
            capo_fis.types.create_experiment_template_target_input._serialize_json(
                value
            )
        )
    return out
