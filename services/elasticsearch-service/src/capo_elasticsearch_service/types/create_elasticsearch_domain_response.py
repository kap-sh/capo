"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CreateElasticsearchDomainResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.elasticsearch_domain_status


class CreateElasticsearchDomainResponse(TypedDict, closed=True):
    domain_status: NotRequired[
        "capo_elasticsearch_service.types.elasticsearch_domain_status.ElasticsearchDomainStatus"
    ]
    """<p>The status of the newly created Elasticsearch domain. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateElasticsearchDomainResponse:
    out: CreateElasticsearchDomainResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainStatus") is not None:
        import capo_elasticsearch_service.types.elasticsearch_domain_status

        out["domain_status"] = (
            capo_elasticsearch_service.types.elasticsearch_domain_status._deserialize_json(
                data["DomainStatus"]
            )
        )
    return out
