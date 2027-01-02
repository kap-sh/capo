"""Generated from Smithy shape ``com.amazonaws.devopsguru#TagCostEstimationResourceCollectionFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.tag_cost_estimation_resource_collection_filter

TagCostEstimationResourceCollectionFilters: TypeAlias = list[
    "capo_devops_guru.types.tag_cost_estimation_resource_collection_filter.TagCostEstimationResourceCollectionFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TagCostEstimationResourceCollectionFilters) -> list:
    import capo_devops_guru.types.tag_cost_estimation_resource_collection_filter

    out: list = []
    for item in value:
        out.append(
            capo_devops_guru.types.tag_cost_estimation_resource_collection_filter._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> TagCostEstimationResourceCollectionFilters:
    import capo_devops_guru.types.tag_cost_estimation_resource_collection_filter

    out: TagCostEstimationResourceCollectionFilters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.tag_cost_estimation_resource_collection_filter._deserialize_json(
                item
            )
        )
    return out
