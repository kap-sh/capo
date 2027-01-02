"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ReservedElasticsearchInstanceOfferingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.reserved_elasticsearch_instance_offering

ReservedElasticsearchInstanceOfferingList: TypeAlias = list[
    "capo_elasticsearch_service.types.reserved_elasticsearch_instance_offering.ReservedElasticsearchInstanceOffering"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReservedElasticsearchInstanceOfferingList:
    import capo_elasticsearch_service.types.reserved_elasticsearch_instance_offering

    out: ReservedElasticsearchInstanceOfferingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.reserved_elasticsearch_instance_offering._deserialize_json(
                item
            )
        )
    return out
