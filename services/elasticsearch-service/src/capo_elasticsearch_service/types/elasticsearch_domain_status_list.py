"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ElasticsearchDomainStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.elasticsearch_domain_status

ElasticsearchDomainStatusList: TypeAlias = list[
    "capo_elasticsearch_service.types.elasticsearch_domain_status.ElasticsearchDomainStatus"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ElasticsearchDomainStatusList:
    import capo_elasticsearch_service.types.elasticsearch_domain_status

    out: ElasticsearchDomainStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.elasticsearch_domain_status._deserialize_json(
                item
            )
        )
    return out
