"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateActionParameterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_action_parameter
    import capo_fis.types.experiment_template_action_parameter_name

ExperimentTemplateActionParameterMap: TypeAlias = dict[
    "capo_fis.types.experiment_template_action_parameter_name.ExperimentTemplateActionParameterName",
    "capo_fis.types.experiment_template_action_parameter.ExperimentTemplateActionParameter",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ExperimentTemplateActionParameterMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> ExperimentTemplateActionParameterMap:
    out: ExperimentTemplateActionParameterMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
