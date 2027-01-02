"""Generated from Smithy shape ``com.amazonaws.quicksight#SpaceResourceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.space_resource_summary

SpaceResourceSummaries: TypeAlias = list[
    "capo_quicksight.types.space_resource_summary.SpaceResourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SpaceResourceSummaries:
    import capo_quicksight.types.space_resource_summary

    out: SpaceResourceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.space_resource_summary._deserialize_json(item))
    return out
