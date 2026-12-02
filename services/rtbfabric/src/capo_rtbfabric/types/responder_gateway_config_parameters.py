"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ResponderGatewayConfigParameters``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.client_routing_policy
    import capo_rtbfabric.types.domain_name
    import capo_rtbfabric.types.listener_config
    import capo_rtbfabric.types.managed_endpoint_configuration
    import capo_rtbfabric.types.protocol
    import capo_rtbfabric.types.trust_store_configuration


class ResponderGatewayConfigParameters(TypedDict, closed=True):
    description: NotRequired["str"]
    """<p>The gateway's description.</p>"""
    client_routing_policy: NotRequired[
        "capo_rtbfabric.types.client_routing_policy.ClientRoutingPolicy"
    ]
    """<p>The gateway's client routing policy.</p>"""
    domain_name: NotRequired["capo_rtbfabric.types.domain_name.DomainName"]
    """<p>The gateway's domain name.</p>"""
    port: "int"
    """<p>The networking port.</p>"""
    protocol: "capo_rtbfabric.types.protocol.Protocol"
    """<p>The networking protocol.</p>"""
    listener_config: NotRequired["capo_rtbfabric.types.listener_config.ListenerConfig"]
    trust_store_configuration: NotRequired[
        "capo_rtbfabric.types.trust_store_configuration.TrustStoreConfiguration"
    ]
    managed_endpoint_configuration: NotRequired[
        "capo_rtbfabric.types.managed_endpoint_configuration.ManagedEndpointConfiguration"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: ResponderGatewayConfigParameters) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "client_routing_policy" in value:
        import capo_rtbfabric.types.client_routing_policy

        out["clientRoutingPolicy"] = (
            capo_rtbfabric.types.client_routing_policy.serialize_json(
                value["client_routing_policy"]
            )
        )
    if "domain_name" in value:
        out["domainName"] = value["domain_name"]
    out["port"] = value["port"]
    import capo_rtbfabric.types.protocol

    out["protocol"] = capo_rtbfabric.types.protocol.serialize_json(value["protocol"])
    if "listener_config" in value:
        import capo_rtbfabric.types.listener_config

        out["listenerConfig"] = capo_rtbfabric.types.listener_config.serialize_json(
            value["listener_config"]
        )
    if "trust_store_configuration" in value:
        import capo_rtbfabric.types.trust_store_configuration

        out["trustStoreConfiguration"] = (
            capo_rtbfabric.types.trust_store_configuration.serialize_json(
                value["trust_store_configuration"]
            )
        )
    if "managed_endpoint_configuration" in value:
        import capo_rtbfabric.types.managed_endpoint_configuration

        out["managedEndpointConfiguration"] = (
            capo_rtbfabric.types.managed_endpoint_configuration.serialize_json(
                value["managed_endpoint_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> ResponderGatewayConfigParameters:
    out: ResponderGatewayConfigParameters = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("clientRoutingPolicy") is not None:
        import capo_rtbfabric.types.client_routing_policy

        out["client_routing_policy"] = (
            capo_rtbfabric.types.client_routing_policy.deserialize_json(
                data["clientRoutingPolicy"]
            )
        )
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("port") is not None:
        out["port"] = data["port"]
    else:
        out["port"] = 0
    if data.get("protocol") is not None:
        import capo_rtbfabric.types.protocol

        out["protocol"] = capo_rtbfabric.types.protocol.deserialize_json(
            data["protocol"]
        )
    else:
        import typing

        out["protocol"] = typing.cast("capo_rtbfabric.types.protocol.Protocol", "")
    if data.get("listenerConfig") is not None:
        import capo_rtbfabric.types.listener_config

        out["listener_config"] = capo_rtbfabric.types.listener_config.deserialize_json(
            data["listenerConfig"]
        )
    if data.get("trustStoreConfiguration") is not None:
        import capo_rtbfabric.types.trust_store_configuration

        out["trust_store_configuration"] = (
            capo_rtbfabric.types.trust_store_configuration.deserialize_json(
                data["trustStoreConfiguration"]
            )
        )
    if data.get("managedEndpointConfiguration") is not None:
        import capo_rtbfabric.types.managed_endpoint_configuration

        out["managed_endpoint_configuration"] = (
            capo_rtbfabric.types.managed_endpoint_configuration.deserialize_json(
                data["managedEndpointConfiguration"]
            )
        )
    return out


def redact_sensitive(value: ResponderGatewayConfigParameters) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "trust_store_configuration" in value:
        import capo_rtbfabric.types.trust_store_configuration

        out["trust_store_configuration"] = (
            capo_rtbfabric.types.trust_store_configuration.redact_sensitive(
                value["trust_store_configuration"]
            )
        )
    if "managed_endpoint_configuration" in value:
        import capo_rtbfabric.types.managed_endpoint_configuration

        out["managed_endpoint_configuration"] = (
            capo_rtbfabric.types.managed_endpoint_configuration.redact_sensitive(
                value["managed_endpoint_configuration"]
            )
        )
    return out
