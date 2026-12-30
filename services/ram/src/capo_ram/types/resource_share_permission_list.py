"""Generated from Smithy shape ``com.amazonaws.ram#ResourceSharePermissionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.resource_share_permission_summary

ResourceSharePermissionList: TypeAlias = list[
    "capo_ram.types.resource_share_permission_summary.ResourceSharePermissionSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ResourceSharePermissionList:
    import capo_ram.types.resource_share_permission_summary

    out: ResourceSharePermissionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ram.types.resource_share_permission_summary.deserialize_json(item)
        )
    return out
