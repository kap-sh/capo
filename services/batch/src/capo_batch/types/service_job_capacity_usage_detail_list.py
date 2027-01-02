"""Generated from Smithy shape ``com.amazonaws.batch#ServiceJobCapacityUsageDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.service_job_capacity_usage_detail

ServiceJobCapacityUsageDetailList: TypeAlias = list[
    "capo_batch.types.service_job_capacity_usage_detail.ServiceJobCapacityUsageDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceJobCapacityUsageDetailList:
    import capo_batch.types.service_job_capacity_usage_detail

    out: ServiceJobCapacityUsageDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_batch.types.service_job_capacity_usage_detail._deserialize_json(item)
        )
    return out
