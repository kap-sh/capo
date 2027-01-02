"""Generated from Smithy shape ``com.amazonaws.batch#QuotaShareCapacityLimits``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.quota_share_capacity_limit

QuotaShareCapacityLimits: TypeAlias = list[
    "capo_batch.types.quota_share_capacity_limit.QuotaShareCapacityLimit"
]


# --- restJson1 ser/de ---
def _serialize_json(value: QuotaShareCapacityLimits) -> list:
    import capo_batch.types.quota_share_capacity_limit

    out: list = []
    for item in value:
        out.append(capo_batch.types.quota_share_capacity_limit._serialize_json(item))
    return out


def _deserialize_json(data: list) -> QuotaShareCapacityLimits:
    import capo_batch.types.quota_share_capacity_limit

    out: QuotaShareCapacityLimits = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.quota_share_capacity_limit._deserialize_json(item))
    return out
