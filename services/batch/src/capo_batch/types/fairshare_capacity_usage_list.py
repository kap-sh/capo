"""Generated from Smithy shape ``com.amazonaws.batch#FairshareCapacityUsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.fairshare_capacity_usage

FairshareCapacityUsageList: TypeAlias = list[
    "capo_batch.types.fairshare_capacity_usage.FairshareCapacityUsage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FairshareCapacityUsageList:
    import capo_batch.types.fairshare_capacity_usage

    out: FairshareCapacityUsageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.fairshare_capacity_usage._deserialize_json(item))
    return out
