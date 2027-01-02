"""Generated from Smithy shape ``com.amazonaws.batch#ConsumableResourceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.consumable_resource_summary

ConsumableResourceSummaryList: TypeAlias = list[
    "capo_batch.types.consumable_resource_summary.ConsumableResourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConsumableResourceSummaryList:
    import capo_batch.types.consumable_resource_summary

    out: ConsumableResourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.consumable_resource_summary._deserialize_json(item))
    return out
