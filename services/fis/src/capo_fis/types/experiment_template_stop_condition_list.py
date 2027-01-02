"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateStopConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_stop_condition

ExperimentTemplateStopConditionList: TypeAlias = list[
    "capo_fis.types.experiment_template_stop_condition.ExperimentTemplateStopCondition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExperimentTemplateStopConditionList:
    import capo_fis.types.experiment_template_stop_condition

    out: ExperimentTemplateStopConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fis.types.experiment_template_stop_condition._deserialize_json(item)
        )
    return out
