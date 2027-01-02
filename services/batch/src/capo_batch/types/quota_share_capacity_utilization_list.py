"""Generated from Smithy shape ``com.amazonaws.batch#QuotaShareCapacityUtilizationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.quota_share_capacity_utilization

QuotaShareCapacityUtilizationList: TypeAlias = list[
    "capo_batch.types.quota_share_capacity_utilization.QuotaShareCapacityUtilization"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuotaShareCapacityUtilizationList:
    import capo_batch.types.quota_share_capacity_utilization

    out: QuotaShareCapacityUtilizationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_batch.types.quota_share_capacity_utilization._deserialize_json(item)
        )
    return out
