"""Generated from Smithy shape ``com.amazonaws.batch#QuotaShareCapacityUsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.quota_share_capacity_usage

QuotaShareCapacityUsageList: TypeAlias = list[
    "capo_batch.types.quota_share_capacity_usage.QuotaShareCapacityUsage"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> QuotaShareCapacityUsageList:
    import capo_batch.types.quota_share_capacity_usage

    out: QuotaShareCapacityUsageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.quota_share_capacity_usage.deserialize_json(item))
    return out
