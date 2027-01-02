"""Generated from Smithy shape ``com.amazonaws.iotsitewise#HierarchyMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.hierarchy_mapping

HierarchyMappings: TypeAlias = list[
    "capo_iotsitewise.types.hierarchy_mapping.HierarchyMapping"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HierarchyMappings:
    import capo_iotsitewise.types.hierarchy_mapping

    out: HierarchyMappings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.hierarchy_mapping._deserialize_json(item))
    return out
