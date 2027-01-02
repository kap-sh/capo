"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DescribeElasticsearchDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.domain_name


class DescribeElasticsearchDomainRequest(TypedDict, closed=True):
    domain_name: "capo_elasticsearch_service.types.domain_name.DomainName"
    """<p>The name of the Elasticsearch domain for which you want information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeElasticsearchDomainRequest) -> dict:
    out: dict = {}
    return out
