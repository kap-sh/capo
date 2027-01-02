"""Generated from Smithy shape ``com.amazonaws.mediaconnect#Output``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_integer
    import capo_mediaconnect.types.__list_of_media_stream_output_configuration
    import capo_mediaconnect.types.encryption
    import capo_mediaconnect.types.flow_transit_encryption
    import capo_mediaconnect.types.output_status
    import capo_mediaconnect.types.state
    import capo_mediaconnect.types.transport
    import capo_mediaconnect.types.vpc_interface_attachment


class Output(TypedDict, closed=True):
    data_transfer_subscriber_fee_percent: NotRequired["int"]
    """<p> Percentage from 0-100 of the data transfer cost to be billed to the subscriber.</p>"""
    description: NotRequired["str"]
    """<p> A description of the output.</p>"""
    destination: NotRequired["str"]
    """<p> The address where you want to send the output.</p>"""
    encryption: NotRequired["capo_mediaconnect.types.encryption.Encryption"]
    """<p> The type of key used for the encryption. If no keyType is provided, the service will use the default setting (static-key).</p>"""
    entitlement_arn: NotRequired["str"]
    """<p> The ARN of the entitlement on the originator''s flow. This value is relevant only on entitled flows.</p>"""
    listener_address: NotRequired["str"]
    """<p> The IP address that the receiver requires in order to establish a connection with the flow. For public networking, the ListenerAddress is represented by the elastic IP address of the flow. For private networking, the ListenerAddress is represented by the elastic network interface IP address of the VPC. This field applies only to outputs that use the Zixi pull or SRT listener protocol.</p>"""
    media_live_input_arn: NotRequired["str"]
    """<p> The input ARN of the MediaLive channel. This parameter is relevant only for outputs that were added by creating a MediaLive input.</p>"""
    media_stream_output_configurations: NotRequired[
        "capo_mediaconnect.types.__list_of_media_stream_output_configuration.__listOfMediaStreamOutputConfiguration"
    ]
    """<p> The configuration for each media stream that is associated with the output.</p>"""
    name: NotRequired["str"]
    """<p> The name of the output. This value must be unique within the current flow.</p>"""
    output_arn: NotRequired["str"]
    """<p> The ARN of the output.</p>"""
    port: NotRequired["int"]
    """<p> The port to use when content is distributed to this output.</p>"""
    transport: NotRequired["capo_mediaconnect.types.transport.Transport"]
    """<p> Attributes related to the transport stream that are used in the output.</p>"""
    vpc_interface_attachment: NotRequired[
        "capo_mediaconnect.types.vpc_interface_attachment.VpcInterfaceAttachment"
    ]
    """<p> The name of the VPC interface attachment to use for this output.</p>"""
    bridge_arn: NotRequired["str"]
    """<p> The ARN of the bridge added to this output.</p>"""
    bridge_ports: NotRequired[
        "capo_mediaconnect.types.__list_of_integer.__listOfInteger"
    ]
    """<p> The bridge output ports currently in use.</p>"""
    output_status: NotRequired["capo_mediaconnect.types.output_status.OutputStatus"]
    """<p> An indication of whether the output is transmitting data or not.</p>"""
    peer_ip_address: NotRequired["str"]
    """<p>The IP address of the device that is currently receiving content from this output.</p> <note> <ul> <li> <p>For outputs that use protocols where you specify the destination (such as SRT Caller or Zixi Push), this value matches the configured destination address.</p> </li> <li> <p>For outputs that use listener protocols (such as SRT Listener), this value shows the address of the connected receiver. </p> </li> <li> <p>Peer IP addresses aren't available for entitlements, managed MediaLive outputs, NDI® sources and outputs, and CDI/ST2110 outputs. </p> </li> <li> <p>The peer IP address might not be visible for flows that haven't been started yet, or flows that were started before May 2025. In these cases, restart your flow to see the peer IP address.</p> </li> </ul> </note>"""
    router_integration_state: NotRequired["capo_mediaconnect.types.state.State"]
    """<p>Indicates if router integration is enabled or disabled on the flow output.</p>"""
    router_integration_transit_encryption: NotRequired[
        "capo_mediaconnect.types.flow_transit_encryption.FlowTransitEncryption"
    ]
    """<p>The encryption configuration for the output when router integration is enabled.</p>"""
    connected_router_input_arn: NotRequired["str"]
    """<p>The ARN of the router input that's connected to this flow output.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Output:
    out: Output = {}  # type: ignore[typeddict-item]
    if data.get("dataTransferSubscriberFeePercent") is not None:
        out["data_transfer_subscriber_fee_percent"] = data[
            "dataTransferSubscriberFeePercent"
        ]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("destination") is not None:
        out["destination"] = data["destination"]
    if data.get("encryption") is not None:
        import capo_mediaconnect.types.encryption

        out["encryption"] = capo_mediaconnect.types.encryption._deserialize_json(
            data["encryption"]
        )
    if data.get("entitlementArn") is not None:
        out["entitlement_arn"] = data["entitlementArn"]
    if data.get("listenerAddress") is not None:
        out["listener_address"] = data["listenerAddress"]
    if data.get("mediaLiveInputArn") is not None:
        out["media_live_input_arn"] = data["mediaLiveInputArn"]
    if data.get("mediaStreamOutputConfigurations") is not None:
        import capo_mediaconnect.types.__list_of_media_stream_output_configuration

        out["media_stream_output_configurations"] = (
            capo_mediaconnect.types.__list_of_media_stream_output_configuration._deserialize_json(
                data["mediaStreamOutputConfigurations"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("outputArn") is not None:
        out["output_arn"] = data["outputArn"]
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("transport") is not None:
        import capo_mediaconnect.types.transport

        out["transport"] = capo_mediaconnect.types.transport._deserialize_json(
            data["transport"]
        )
    if data.get("vpcInterfaceAttachment") is not None:
        import capo_mediaconnect.types.vpc_interface_attachment

        out["vpc_interface_attachment"] = (
            capo_mediaconnect.types.vpc_interface_attachment._deserialize_json(
                data["vpcInterfaceAttachment"]
            )
        )
    if data.get("bridgeArn") is not None:
        out["bridge_arn"] = data["bridgeArn"]
    if data.get("bridgePorts") is not None:
        import capo_mediaconnect.types.__list_of_integer

        out["bridge_ports"] = (
            capo_mediaconnect.types.__list_of_integer._deserialize_json(
                data["bridgePorts"]
            )
        )
    if data.get("outputStatus") is not None:
        import capo_mediaconnect.types.output_status

        out["output_status"] = capo_mediaconnect.types.output_status._deserialize_json(
            data["outputStatus"]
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
    if data.get("routerIntegrationTransitEncryption") is not None:
        import capo_mediaconnect.types.flow_transit_encryption

        out["router_integration_transit_encryption"] = (
            capo_mediaconnect.types.flow_transit_encryption._deserialize_json(
                data["routerIntegrationTransitEncryption"]
            )
        )
    if data.get("connectedRouterInputArn") is not None:
        out["connected_router_input_arn"] = data["connectedRouterInputArn"]
    return out
