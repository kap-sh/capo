"""Generated from Smithy shape ``com.amazonaws.mediaconnect#Source``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_media_stream_source_configuration
    import capo_mediaconnect.types.encryption
    import capo_mediaconnect.types.flow_transit_encryption
    import capo_mediaconnect.types.gateway_bridge_source
    import capo_mediaconnect.types.state
    import capo_mediaconnect.types.transport


class Source(TypedDict, closed=True):
    data_transfer_subscriber_fee_percent: NotRequired["int"]
    """<p> Percentage from 0-100 of the data transfer cost to be billed to the subscriber.</p>"""
    decryption: NotRequired["capo_mediaconnect.types.encryption.Encryption"]
    """<p> The type of encryption that is used on the content ingested from this source.</p>"""
    description: NotRequired["str"]
    """<p> A description for the source. This value is not used or seen outside of the current MediaConnect account.</p>"""
    entitlement_arn: NotRequired["str"]
    """<p> The ARN of the entitlement that allows you to subscribe to content that comes from another Amazon Web Services account. The entitlement is set by the content originator and the ARN is generated as part of the originator's flow.</p>"""
    ingest_ip: NotRequired["str"]
    """<p> The IP address that the flow will be listening on for incoming content.</p>"""
    ingest_port: NotRequired["int"]
    """<p> The port that the flow will be listening on for incoming content.</p>"""
    media_stream_source_configurations: NotRequired[
        "capo_mediaconnect.types.__list_of_media_stream_source_configuration.__listOfMediaStreamSourceConfiguration"
    ]
    """<p> The media streams that are associated with the source, and the parameters for those associations.</p>"""
    name: NotRequired["str"]
    """<p> The name of the source.</p>"""
    sender_control_port: NotRequired["int"]
    """<p> The port that the flow uses to send outbound requests to initiate connection with the sender.</p>"""
    sender_ip_address: NotRequired["str"]
    """<p> The IP address that the flow communicates with to initiate connection with the sender.</p>"""
    source_arn: NotRequired["str"]
    """<p> The ARN of the source.</p>"""
    transport: NotRequired["capo_mediaconnect.types.transport.Transport"]
    """<p> Attributes related to the transport stream that are used in the source.</p>"""
    vpc_interface_name: NotRequired["str"]
    """<p> The name of the VPC interface that is used for this source.</p>"""
    whitelist_cidr: NotRequired["str"]
    """<p> The range of IP addresses that should be allowed to contribute content to your source. These IP addresses should be in the form of a Classless Inter-Domain Routing (CIDR) block; for example, 10.0.0.0/16.</p>"""
    gateway_bridge_source: NotRequired[
        "capo_mediaconnect.types.gateway_bridge_source.GatewayBridgeSource"
    ]
    """<p> The source configuration for cloud flows receiving a stream from a bridge.</p>"""
    peer_ip_address: NotRequired["str"]
    """<p>The IP address of the device that is currently sending content to this source. </p> <note> <ul> <li> <p>For sources that use protocols where you specify the origin (such as SRT Caller), this value matches the configured origin address. </p> </li> <li> <p>For sources that use listener protocols (such as SRT Listener or RTP), this value shows the address of the connected sender. </p> </li> <li> <p>Peer IP addresses aren't available for entitlements and CDI/ST2110 sources.</p> </li> <li> <p>The peer IP address might not be visible for flows that haven't been started yet, or flows that were started before May 2025. In these cases, restart your flow to see the peer IP address.</p> </li> </ul> </note>"""
    router_integration_state: NotRequired["capo_mediaconnect.types.state.State"]
    """<p>Indicates if router integration is enabled or disabled on the flow source.</p>"""
    router_integration_transit_decryption: NotRequired[
        "capo_mediaconnect.types.flow_transit_encryption.FlowTransitEncryption"
    ]
    """<p>The decryption configuration for the flow source when router integration is enabled.</p>"""
    connected_router_output_arn: NotRequired["str"]
    """<p>The ARN of the router output that's currently connected to this source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Source:
    out: Source = {}  # type: ignore[typeddict-item]
    if data.get("dataTransferSubscriberFeePercent") is not None:
        out["data_transfer_subscriber_fee_percent"] = data[
            "dataTransferSubscriberFeePercent"
        ]
    if data.get("decryption") is not None:
        import capo_mediaconnect.types.encryption

        out["decryption"] = capo_mediaconnect.types.encryption._deserialize_json(
            data["decryption"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("entitlementArn") is not None:
        out["entitlement_arn"] = data["entitlementArn"]
    if data.get("ingestIp") is not None:
        out["ingest_ip"] = data["ingestIp"]
    if data.get("ingestPort") is not None:
        out["ingest_port"] = data["ingestPort"]
    if data.get("mediaStreamSourceConfigurations") is not None:
        import capo_mediaconnect.types.__list_of_media_stream_source_configuration

        out["media_stream_source_configurations"] = (
            capo_mediaconnect.types.__list_of_media_stream_source_configuration._deserialize_json(
                data["mediaStreamSourceConfigurations"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("senderControlPort") is not None:
        out["sender_control_port"] = data["senderControlPort"]
    if data.get("senderIpAddress") is not None:
        out["sender_ip_address"] = data["senderIpAddress"]
    if data.get("sourceArn") is not None:
        out["source_arn"] = data["sourceArn"]
    if data.get("transport") is not None:
        import capo_mediaconnect.types.transport

        out["transport"] = capo_mediaconnect.types.transport._deserialize_json(
            data["transport"]
        )
    if data.get("vpcInterfaceName") is not None:
        out["vpc_interface_name"] = data["vpcInterfaceName"]
    if data.get("whitelistCidr") is not None:
        out["whitelist_cidr"] = data["whitelistCidr"]
    if data.get("gatewayBridgeSource") is not None:
        import capo_mediaconnect.types.gateway_bridge_source

        out["gateway_bridge_source"] = (
            capo_mediaconnect.types.gateway_bridge_source._deserialize_json(
                data["gatewayBridgeSource"]
            )
        )
    if data.get("peerIpAddress") is not None:
        out["peer_ip_address"] = data["peerIpAddress"]
    if data.get("routerIntegrationState") is not None:
        import capo_mediaconnect.types.state

        out["router_integration_state"] = (
            capo_mediaconnect.types.state._deserialize_json(
                data["routerIntegrationState"]
            )
        )
    if data.get("routerIntegrationTransitDecryption") is not None:
        import capo_mediaconnect.types.flow_transit_encryption

        out["router_integration_transit_decryption"] = (
            capo_mediaconnect.types.flow_transit_encryption._deserialize_json(
                data["routerIntegrationTransitDecryption"]
            )
        )
    if data.get("connectedRouterOutputArn") is not None:
        out["connected_router_output_arn"] = data["connectedRouterOutputArn"]
    return out
