"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#SyncResourceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.sync_resource_summary

SyncResourceSummaries: TypeAlias = list[
    "capo_iottwinmaker.types.sync_resource_summary.SyncResourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SyncResourceSummaries:
    import capo_iottwinmaker.types.sync_resource_summary

    out: SyncResourceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iottwinmaker.types.sync_resource_summary._deserialize_json(item)
        )
    return out
