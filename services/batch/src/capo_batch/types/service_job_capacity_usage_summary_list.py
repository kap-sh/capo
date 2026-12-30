"""Generated from Smithy shape ``com.amazonaws.batch#ServiceJobCapacityUsageSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.service_job_capacity_usage_summary

ServiceJobCapacityUsageSummaryList: TypeAlias = list[
    "capo_batch.types.service_job_capacity_usage_summary.ServiceJobCapacityUsageSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ServiceJobCapacityUsageSummaryList:
    import capo_batch.types.service_job_capacity_usage_summary

    out: ServiceJobCapacityUsageSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_batch.types.service_job_capacity_usage_summary.deserialize_json(item)
        )
    return out
