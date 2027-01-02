"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateTargetFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_target_filter

ExperimentTemplateTargetFilterList: TypeAlias = list[
    "capo_fis.types.experiment_template_target_filter.ExperimentTemplateTargetFilter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExperimentTemplateTargetFilterList:
    import capo_fis.types.experiment_template_target_filter

    out: ExperimentTemplateTargetFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fis.types.experiment_template_target_filter._deserialize_json(item)
        )
    return out
