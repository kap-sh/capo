"""Generated from Smithy shape ``com.amazonaws.opensearch#InboundConnection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.connection_id
    import capo_opensearch.types.connection_mode
    import capo_opensearch.types.domain_information_container
    import capo_opensearch.types.inbound_connection_status


class InboundConnection(TypedDict, closed=True):
    local_domain_info: NotRequired[
        "capo_opensearch.types.domain_information_container.DomainInformationContainer"
    ]
    """<p>Information about the source (local) domain.</p>"""
    remote_domain_info: NotRequired[
        "capo_opensearch.types.domain_information_container.DomainInformationContainer"
    ]
    """<p>Information about the destination (remote) domain.</p>"""
    connection_id: NotRequired["capo_opensearch.types.connection_id.ConnectionId"]
    """<p>The unique identifier of the connection.</p>"""
    connection_status: NotRequired[
        "capo_opensearch.types.inbound_connection_status.InboundConnectionStatus"
    ]
    """<p>The current status of the connection.</p>"""
    connection_mode: NotRequired["capo_opensearch.types.connection_mode.ConnectionMode"]
    """<p>The connection mode.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InboundConnection:
    out: InboundConnection = {}  # type: ignore[typeddict-item]
    if data.get("LocalDomainInfo") is not None:
        import capo_opensearch.types.domain_information_container

        out["local_domain_info"] = (
            capo_opensearch.types.domain_information_container._deserialize_json(
                data["LocalDomainInfo"]
            )
        )
    if data.get("RemoteDomainInfo") is not None:
        import capo_opensearch.types.domain_information_container

        out["remote_domain_info"] = (
            capo_opensearch.types.domain_information_container._deserialize_json(
                data["RemoteDomainInfo"]
            )
        )
    if data.get("ConnectionId") is not None:
        out["connection_id"] = data["ConnectionId"]
    if data.get("ConnectionStatus") is not None:
        import capo_opensearch.types.inbound_connection_status

        out["connection_status"] = (
            capo_opensearch.types.inbound_connection_status._deserialize_json(
                data["ConnectionStatus"]
            )
        )
    if data.get("ConnectionMode") is not None:
        import capo_opensearch.types.connection_mode

        out["connection_mode"] = (
            capo_opensearch.types.connection_mode._deserialize_json(
                data["ConnectionMode"]
            )
        )
    return out
