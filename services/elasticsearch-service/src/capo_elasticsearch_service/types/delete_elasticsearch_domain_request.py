"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DeleteElasticsearchDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.domain_name


class DeleteElasticsearchDomainRequest(TypedDict, closed=True):
    domain_name: "capo_elasticsearch_service.types.domain_name.DomainName"
    """<p>The name of the Elasticsearch domain that you want to permanently delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteElasticsearchDomainRequest) -> dict:
    out: dict = {}
    return out
