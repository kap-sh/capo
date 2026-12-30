"""Generated from Smithy shape ``com.amazonaws.resourcegroups#PendingResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups.types.pending_resource

PendingResourceList: TypeAlias = list[
    "capo_resource_groups.types.pending_resource.PendingResource"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> PendingResourceList:
    import capo_resource_groups.types.pending_resource

    out: PendingResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resource_groups.types.pending_resource.deserialize_json(item))
    return out
