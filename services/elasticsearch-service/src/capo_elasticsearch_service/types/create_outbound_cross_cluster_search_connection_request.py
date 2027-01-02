"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CreateOutboundCrossClusterSearchConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.connection_alias
    import capo_elasticsearch_service.types.domain_information


class CreateOutboundCrossClusterSearchConnectionRequest(TypedDict, closed=True):
    source_domain_info: (
        "capo_elasticsearch_service.types.domain_information.DomainInformation"
    )
    """<p>Specifies the <code><a>DomainInformation</a></code> for the source Elasticsearch domain.</p>"""
    destination_domain_info: (
        "capo_elasticsearch_service.types.domain_information.DomainInformation"
    )
    """<p>Specifies the <code><a>DomainInformation</a></code> for the destination Elasticsearch domain.</p>"""
    connection_alias: (
        "capo_elasticsearch_service.types.connection_alias.ConnectionAlias"
    )
    """<p>Specifies the connection alias that will be used by the customer for this connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateOutboundCrossClusterSearchConnectionRequest) -> dict:
    out: dict = {}
    import capo_elasticsearch_service.types.domain_information

    out["SourceDomainInfo"] = (
        capo_elasticsearch_service.types.domain_information._serialize_json(
            value["source_domain_info"]
        )
    )
    import capo_elasticsearch_service.types.domain_information

    out["DestinationDomainInfo"] = (
        capo_elasticsearch_service.types.domain_information._serialize_json(
            value["destination_domain_info"]
        )
    )
    out["ConnectionAlias"] = value["connection_alias"]
    return out
