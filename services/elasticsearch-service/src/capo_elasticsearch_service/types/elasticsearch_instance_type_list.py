"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ElasticsearchInstanceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.es_partition_instance_type

ElasticsearchInstanceTypeList: TypeAlias = list[
    "capo_elasticsearch_service.types.es_partition_instance_type.ESPartitionInstanceType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ElasticsearchInstanceTypeList:
    import capo_elasticsearch_service.types.es_partition_instance_type

    out: ElasticsearchInstanceTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.es_partition_instance_type._deserialize_json(
                item
            )
        )
    return out
