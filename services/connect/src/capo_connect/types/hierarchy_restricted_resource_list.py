"""Generated from Smithy shape ``com.amazonaws.connect#HierarchyRestrictedResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.hierarchy_restricted_resource_name

HierarchyRestrictedResourceList: TypeAlias = list[
    "capo_connect.types.hierarchy_restricted_resource_name.HierarchyRestrictedResourceName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HierarchyRestrictedResourceList) -> list:
    return list(value)


def _deserialize_json(data: list) -> HierarchyRestrictedResourceList:
    return [item for item in data if item is not None]
