"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ReservedElasticsearchInstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.reserved_elasticsearch_instance

ReservedElasticsearchInstanceList: TypeAlias = list[
    "capo_elasticsearch_service.types.reserved_elasticsearch_instance.ReservedElasticsearchInstance"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReservedElasticsearchInstanceList:
    import capo_elasticsearch_service.types.reserved_elasticsearch_instance

    out: ReservedElasticsearchInstanceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.reserved_elasticsearch_instance._deserialize_json(
                item
            )
        )
    return out
