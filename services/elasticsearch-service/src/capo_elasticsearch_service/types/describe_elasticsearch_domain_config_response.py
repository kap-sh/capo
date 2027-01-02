"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DescribeElasticsearchDomainConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_elasticsearch_service.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.elasticsearch_domain_config


class DescribeElasticsearchDomainConfigResponse(TypedDict, closed=True):
    domain_config: "capo_elasticsearch_service.types.elasticsearch_domain_config.ElasticsearchDomainConfig"
    """<p>The configuration information of the domain requested in the <code>DescribeElasticsearchDomainConfig</code> request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeElasticsearchDomainConfigResponse:
    out: DescribeElasticsearchDomainConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainConfig") is not None:
        import capo_elasticsearch_service.types.elasticsearch_domain_config

        out["domain_config"] = (
            capo_elasticsearch_service.types.elasticsearch_domain_config._deserialize_json(
                data["DomainConfig"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeElasticsearchDomainConfigResponse.domain_config required"
        )
    return out
