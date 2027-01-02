"""Generated from Smithy shape ``com.amazonaws.opensearch#CompatibleVersionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.compatible_versions_map

CompatibleVersionsList: TypeAlias = list[
    "capo_opensearch.types.compatible_versions_map.CompatibleVersionsMap"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CompatibleVersionsList:
    import capo_opensearch.types.compatible_versions_map

    out: CompatibleVersionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearch.types.compatible_versions_map._deserialize_json(item)
        )
    return out
