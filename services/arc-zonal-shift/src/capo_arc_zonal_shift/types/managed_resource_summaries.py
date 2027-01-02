"""Generated from Smithy shape ``com.amazonaws.arczonalshift#ManagedResourceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_zonal_shift.types.managed_resource_summary

ManagedResourceSummaries: TypeAlias = list[
    "capo_arc_zonal_shift.types.managed_resource_summary.ManagedResourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ManagedResourceSummaries:
    import capo_arc_zonal_shift.types.managed_resource_summary

    out: ManagedResourceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_zonal_shift.types.managed_resource_summary._deserialize_json(item)
        )
    return out
