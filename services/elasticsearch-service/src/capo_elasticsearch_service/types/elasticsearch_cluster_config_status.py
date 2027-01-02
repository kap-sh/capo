"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ElasticsearchClusterConfigStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_elasticsearch_service.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.elasticsearch_cluster_config
    import capo_elasticsearch_service.types.option_status


class ElasticsearchClusterConfigStatus(TypedDict, closed=True):
    options: "capo_elasticsearch_service.types.elasticsearch_cluster_config.ElasticsearchClusterConfig"
    """<p> Specifies the cluster configuration for the specified Elasticsearch domain.</p>"""
    status: "capo_elasticsearch_service.types.option_status.OptionStatus"
    """<p> Specifies the status of the configuration for the specified Elasticsearch domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ElasticsearchClusterConfigStatus:
    out: ElasticsearchClusterConfigStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_elasticsearch_service.types.elasticsearch_cluster_config

        out["options"] = (
            capo_elasticsearch_service.types.elasticsearch_cluster_config._deserialize_json(
                data["Options"]
            )
        )
    else:
        raise DeserializationError("ElasticsearchClusterConfigStatus.options required")
    if data.get("Status") is not None:
        import capo_elasticsearch_service.types.option_status

        out["status"] = (
            capo_elasticsearch_service.types.option_status._deserialize_json(
                data["Status"]
            )
        )
    else:
        raise DeserializationError("ElasticsearchClusterConfigStatus.status required")
    return out
