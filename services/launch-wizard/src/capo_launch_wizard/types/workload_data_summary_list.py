"""Generated from Smithy shape ``com.amazonaws.launchwizard#WorkloadDataSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_launch_wizard.types.workload_data_summary

WorkloadDataSummaryList: TypeAlias = list[
    "capo_launch_wizard.types.workload_data_summary.WorkloadDataSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkloadDataSummaryList:
    import capo_launch_wizard.types.workload_data_summary

    out: WorkloadDataSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_launch_wizard.types.workload_data_summary._deserialize_json(item)
        )
    return out
