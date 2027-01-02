"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ElasticsearchVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.elasticsearch_version_string

ElasticsearchVersionList: TypeAlias = list[
    "capo_elasticsearch_service.types.elasticsearch_version_string.ElasticsearchVersionString"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ElasticsearchVersionList:
    return [item for item in data if item is not None]
