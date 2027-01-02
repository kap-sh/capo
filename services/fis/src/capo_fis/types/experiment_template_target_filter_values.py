"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateTargetFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_target_filter_value

ExperimentTemplateTargetFilterValues: TypeAlias = list[
    "capo_fis.types.experiment_template_target_filter_value.ExperimentTemplateTargetFilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExperimentTemplateTargetFilterValues) -> list:
    return list(value)


def _deserialize_json(data: list) -> ExperimentTemplateTargetFilterValues:
    return [item for item in data if item is not None]
