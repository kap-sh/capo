"""Generated from Smithy shape ``com.amazonaws.batch#JobCapacityUsageSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.job_capacity_usage_summary

JobCapacityUsageSummaryList: TypeAlias = list[
    "capo_batch.types.job_capacity_usage_summary.JobCapacityUsageSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobCapacityUsageSummaryList:
    import capo_batch.types.job_capacity_usage_summary

    out: JobCapacityUsageSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.job_capacity_usage_summary._deserialize_json(item))
    return out
