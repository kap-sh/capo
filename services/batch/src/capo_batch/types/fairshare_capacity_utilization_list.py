"""Generated from Smithy shape ``com.amazonaws.batch#FairshareCapacityUtilizationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.fairshare_capacity_utilization

FairshareCapacityUtilizationList: TypeAlias = list[
    "capo_batch.types.fairshare_capacity_utilization.FairshareCapacityUtilization"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FairshareCapacityUtilizationList:
    import capo_batch.types.fairshare_capacity_utilization

    out: FairshareCapacityUtilizationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_batch.types.fairshare_capacity_utilization._deserialize_json(item)
        )
    return out
