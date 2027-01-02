"""Generated from Smithy shape ``com.amazonaws.batch#ListJobsByConsumableResourceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.list_jobs_by_consumable_resource_summary

ListJobsByConsumableResourceSummaryList: TypeAlias = list[
    "capo_batch.types.list_jobs_by_consumable_resource_summary.ListJobsByConsumableResourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListJobsByConsumableResourceSummaryList:
    import capo_batch.types.list_jobs_by_consumable_resource_summary

    out: ListJobsByConsumableResourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_batch.types.list_jobs_by_consumable_resource_summary._deserialize_json(
                item
            )
        )
    return out
