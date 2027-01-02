"""Generated from Smithy shape ``com.amazonaws.resourcegroups#FailedResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups.types.failed_resource

FailedResourceList: TypeAlias = list[
    "capo_resource_groups.types.failed_resource.FailedResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedResourceList:
    import capo_resource_groups.types.failed_resource

    out: FailedResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resource_groups.types.failed_resource._deserialize_json(item))
    return out
