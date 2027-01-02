"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_summary

ExperimentSummaryList: TypeAlias = list[
    "capo_fis.types.experiment_summary.ExperimentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExperimentSummaryList:
    import capo_fis.types.experiment_summary

    out: ExperimentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fis.types.experiment_summary._deserialize_json(item))
    return out
