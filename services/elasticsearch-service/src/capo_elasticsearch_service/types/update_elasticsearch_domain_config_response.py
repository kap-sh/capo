"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#UpdateElasticsearchDomainConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticsearch_service.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.dry_run_results
    import capo_elasticsearch_service.types.elasticsearch_domain_config


class UpdateElasticsearchDomainConfigResponse(TypedDict, closed=True):
    domain_config: "capo_elasticsearch_service.types.elasticsearch_domain_config.ElasticsearchDomainConfig"
    """<p>The status of the updated Elasticsearch domain. </p>"""
    dry_run_results: NotRequired[
        "capo_elasticsearch_service.types.dry_run_results.DryRunResults"
    ]
    """<p>Contains result of DryRun. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateElasticsearchDomainConfigResponse:
    out: UpdateElasticsearchDomainConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainConfig") is not None:
        import capo_elasticsearch_service.types.elasticsearch_domain_config

        out["domain_config"] = (
            capo_elasticsearch_service.types.elasticsearch_domain_config._deserialize_json(
                data["DomainConfig"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateElasticsearchDomainConfigResponse.domain_config required"
        )
    if data.get("DryRunResults") is not None:
        import capo_elasticsearch_service.types.dry_run_results

        out["dry_run_results"] = (
            capo_elasticsearch_service.types.dry_run_results._deserialize_json(
                data["DryRunResults"]
            )
        )
    return out
