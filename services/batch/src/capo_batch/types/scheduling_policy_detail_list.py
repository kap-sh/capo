"""Generated from Smithy shape ``com.amazonaws.batch#SchedulingPolicyDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.scheduling_policy_detail

SchedulingPolicyDetailList: TypeAlias = list[
    "capo_batch.types.scheduling_policy_detail.SchedulingPolicyDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SchedulingPolicyDetailList:
    import capo_batch.types.scheduling_policy_detail

    out: SchedulingPolicyDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.scheduling_policy_detail._deserialize_json(item))
    return out
