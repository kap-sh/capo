"""Generated from Smithy shape ``com.amazonaws.batch#SchedulingPolicyListingDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.scheduling_policy_listing_detail

SchedulingPolicyListingDetailList: TypeAlias = list[
    "capo_batch.types.scheduling_policy_listing_detail.SchedulingPolicyListingDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SchedulingPolicyListingDetailList:
    import capo_batch.types.scheduling_policy_listing_detail

    out: SchedulingPolicyListingDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_batch.types.scheduling_policy_listing_detail._deserialize_json(item)
        )
    return out
