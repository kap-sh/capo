"""Generated from Smithy shape ``com.amazonaws.appconfig#ExperimentRunSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.experiment_run_summary

ExperimentRunSummaryList: TypeAlias = list[
    "capo_appconfig.types.experiment_run_summary.ExperimentRunSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExperimentRunSummaryList:
    import capo_appconfig.types.experiment_run_summary

    out: ExperimentRunSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.experiment_run_summary._deserialize_json(item))
    return out
