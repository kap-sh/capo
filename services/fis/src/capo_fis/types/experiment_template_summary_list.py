"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_summary

ExperimentTemplateSummaryList: TypeAlias = list[
    "capo_fis.types.experiment_template_summary.ExperimentTemplateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExperimentTemplateSummaryList:
    import capo_fis.types.experiment_template_summary

    out: ExperimentTemplateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fis.types.experiment_template_summary._deserialize_json(item))
    return out
