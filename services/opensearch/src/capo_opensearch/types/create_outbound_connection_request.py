"""Generated from Smithy shape ``com.amazonaws.opensearch#CreateOutboundConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.connection_alias
    import capo_opensearch.types.connection_mode
    import capo_opensearch.types.connection_properties
    import capo_opensearch.types.domain_information_container


class CreateOutboundConnectionRequest(TypedDict, closed=True):
    local_domain_info: (
        "capo_opensearch.types.domain_information_container.DomainInformationContainer"
    )
    """<p>Name and Region of the source (local) domain.</p>"""
    remote_domain_info: (
        "capo_opensearch.types.domain_information_container.DomainInformationContainer"
    )
    """<p>Name and Region of the destination (remote) domain.</p>"""
    connection_alias: "capo_opensearch.types.connection_alias.ConnectionAlias"
    """<p>Name of the connection.</p>"""
    connection_mode: NotRequired["capo_opensearch.types.connection_mode.ConnectionMode"]
    """<p>The connection mode.</p>"""
    connection_properties: NotRequired[
        "capo_opensearch.types.connection_properties.ConnectionProperties"
    ]
    """<p>The <code>ConnectionProperties</code> for the outbound connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateOutboundConnectionRequest) -> dict:
    out: dict = {}
    import capo_opensearch.types.domain_information_container

    out["LocalDomainInfo"] = (
        capo_opensearch.types.domain_information_container._serialize_json(
            value["local_domain_info"]
        )
    )
    import capo_opensearch.types.domain_information_container

    out["RemoteDomainInfo"] = (
        capo_opensearch.types.domain_information_container._serialize_json(
            value["remote_domain_info"]
        )
    )
    out["ConnectionAlias"] = value["connection_alias"]
    if "connection_mode" in value:
        import capo_opensearch.types.connection_mode

        out["ConnectionMode"] = capo_opensearch.types.connection_mode._serialize_json(
            value["connection_mode"]
        )
    if "connection_properties" in value:
        import capo_opensearch.types.connection_properties

        out["ConnectionProperties"] = (
            capo_opensearch.types.connection_properties._serialize_json(
                value["connection_properties"]
            )
        )
    return out
