"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CompatibleElasticsearchVersionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.compatible_versions_map

CompatibleElasticsearchVersionsList: TypeAlias = list[
    "capo_elasticsearch_service.types.compatible_versions_map.CompatibleVersionsMap"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CompatibleElasticsearchVersionsList:
    import capo_elasticsearch_service.types.compatible_versions_map

    out: CompatibleElasticsearchVersionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.compatible_versions_map._deserialize_json(
                item
            )
        )
    return out
