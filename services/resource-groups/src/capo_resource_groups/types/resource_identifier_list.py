"""Generated from Smithy shape ``com.amazonaws.resourcegroups#ResourceIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups.types.resource_identifier

ResourceIdentifierList: TypeAlias = list[
    "capo_resource_groups.types.resource_identifier.ResourceIdentifier"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceIdentifierList:
    import capo_resource_groups.types.resource_identifier

    out: ResourceIdentifierList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resource_groups.types.resource_identifier._deserialize_json(item)
        )
    return out
