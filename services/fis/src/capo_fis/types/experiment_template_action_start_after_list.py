"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateActionStartAfterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_action_start_after

ExperimentTemplateActionStartAfterList: TypeAlias = list[
    "capo_fis.types.experiment_template_action_start_after.ExperimentTemplateActionStartAfter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExperimentTemplateActionStartAfterList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ExperimentTemplateActionStartAfterList:
    return [item for item in data if item is not None]
