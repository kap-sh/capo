"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateFlowSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_media_stream_source_configuration_request
    import capo_mediaconnect.types.flow_arn
    import capo_mediaconnect.types.flow_transit_encryption
    import capo_mediaconnect.types.ndi_source_settings
    import capo_mediaconnect.types.protocol
    import capo_mediaconnect.types.set_rtmp_push_source_settings
    import capo_mediaconnect.types.state
    import capo_mediaconnect.types.update_encryption
    import capo_mediaconnect.types.update_gateway_bridge_source_request


class UpdateFlowSourceRequest(TypedDict, closed=True):
    decryption: NotRequired[
        "capo_mediaconnect.types.update_encryption.UpdateEncryption"
    ]
    """<p>The type of encryption that is used on the content ingested from the source. </p>"""
    description: NotRequired["str"]
    """<p>A description of the source. This description is not visible outside of the current Amazon Web Services account. </p>"""
    entitlement_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the entitlement that allows you to subscribe to the flow. The entitlement is set by the content originator, and the ARN is generated as part of the originator's flow. </p>"""
    flow_arn: "capo_mediaconnect.types.flow_arn.FlowArn"
    """<p> The ARN of the flow that you want to update. </p>"""
    ingest_port: NotRequired["int"]
    """<p>The port that the flow listens on for incoming content. If the protocol of the source is Zixi, the port must be set to 2088. </p>"""
    max_bitrate: NotRequired["int"]
    """<p>The maximum bitrate for RIST, RTP, and RTP-FEC streams. </p>"""
    max_latency: NotRequired["int"]
    """<p>The maximum latency in milliseconds. This parameter applies only to RIST-based and Zixi-based streams. </p>"""
    max_sync_buffer: NotRequired["int"]
    """<p>The size of the buffer (in milliseconds) to use to sync incoming source data. </p>"""
    media_stream_source_configurations: NotRequired[
        "capo_mediaconnect.types.__list_of_media_stream_source_configuration_request.__listOfMediaStreamSourceConfigurationRequest"
    ]
    """<p>The media stream that is associated with the source, and the parameters for that association. </p>"""
    min_latency: NotRequired["int"]
    """<p>The minimum latency in milliseconds for SRT-based streams. In streams that use the SRT protocol, this value that you set on your MediaConnect source or output represents the minimal potential latency of that connection. The latency of the stream is set to the highest number between the sender’s minimum latency and the receiver’s minimum latency. </p>"""
    protocol: NotRequired["capo_mediaconnect.types.protocol.Protocol"]
    """<p>The protocol that the source uses to deliver the content to MediaConnect. </p> <note> <p>Elemental MediaConnect no longer supports the Fujitsu QoS protocol. This reference is maintained for legacy purposes only.</p> </note>"""
    sender_control_port: NotRequired["int"]
    """<p>The port that the flow uses to send outbound requests to initiate connection with the sender. </p>"""
    sender_ip_address: NotRequired["str"]
    """<p>The IP address that the flow communicates with to initiate connection with the sender. </p>"""
    source_arn: "str"
    """<p>The ARN of the source that you want to update. </p>"""
    source_listener_address: NotRequired["str"]
    """<p>The source IP or domain name for SRT-caller protocol. </p>"""
    source_listener_port: NotRequired["int"]
    """<p>Source port for SRT-caller protocol. </p>"""
    stream_id: NotRequired["str"]
    """<p>The stream ID that you want to use for this transport. This parameter applies only to Zixi and SRT caller-based streams. </p>"""
    vpc_interface_name: NotRequired["str"]
    """<p>The name of the VPC interface that you want to send your output to.</p>"""
    whitelist_cidr: NotRequired["str"]
    """<p>The range of IP addresses that are allowed to contribute content to your source. Format the IP addresses as a Classless Inter-Domain Routing (CIDR) block; for example, 10.0.0.0/16. </p>"""
    gateway_bridge_source: NotRequired[
        "capo_mediaconnect.types.update_gateway_bridge_source_request.UpdateGatewayBridgeSourceRequest"
    ]
    """<p>The source configuration for cloud flows receiving a stream from a bridge. </p>"""
    ndi_source_settings: NotRequired[
        "capo_mediaconnect.types.ndi_source_settings.NdiSourceSettings"
    ]
    """<p> The settings for the NDI source. This includes the exact name of the upstream NDI sender that you want to connect to your source. </p>"""
    router_integration_state: NotRequired["capo_mediaconnect.types.state.State"]
    """<p>Indicates whether to enable or disable router integration for this flow source.</p>"""
    router_integration_transit_decryption: NotRequired[
        "capo_mediaconnect.types.flow_transit_encryption.FlowTransitEncryption"
    ]
    """<p>The encryption configuration for the flow source when router integration is enabled.</p>"""
    rtmp_push_settings: NotRequired[
        "capo_mediaconnect.types.set_rtmp_push_source_settings.SetRtmpPushSourceSettings"
    ]
    """<p>The settings for the RTMP (Real-Time Messaging Protocol) source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateFlowSourceRequest) -> dict:
    out: dict = {}
    if "decryption" in value:
        import capo_mediaconnect.types.update_encryption

        out["decryption"] = capo_mediaconnect.types.update_encryption._serialize_json(
            value["decryption"]
        )
    if "description" in value:
        out["description"] = value["description"]
    if "entitlement_arn" in value:
        out["entitlementArn"] = value["entitlement_arn"]
    if "ingest_port" in value:
        out["ingestPort"] = value["ingest_port"]
    if "max_bitrate" in value:
        out["maxBitrate"] = value["max_bitrate"]
    if "max_latency" in value:
        out["maxLatency"] = value["max_latency"]
    if "max_sync_buffer" in value:
        out["maxSyncBuffer"] = value["max_sync_buffer"]
    if "media_stream_source_configurations" in value:
        import capo_mediaconnect.types.__list_of_media_stream_source_configuration_request

        out["mediaStreamSourceConfigurations"] = (
            capo_mediaconnect.types.__list_of_media_stream_source_configuration_request._serialize_json(
                value["media_stream_source_configurations"]
            )
        )
    if "min_latency" in value:
        out["minLatency"] = value["min_latency"]
    if "protocol" in value:
        import capo_mediaconnect.types.protocol

        out["protocol"] = capo_mediaconnect.types.protocol._serialize_json(
            value["protocol"]
        )
    if "sender_control_port" in value:
        out["senderControlPort"] = value["sender_control_port"]
    if "sender_ip_address" in value:
        out["senderIpAddress"] = value["sender_ip_address"]
    if "source_listener_address" in value:
        out["sourceListenerAddress"] = value["source_listener_address"]
    if "source_listener_port" in value:
        out["sourceListenerPort"] = value["source_listener_port"]
    if "stream_id" in value:
        out["streamId"] = value["stream_id"]
    if "vpc_interface_name" in value:
        out["vpcInterfaceName"] = value["vpc_interface_name"]
    if "whitelist_cidr" in value:
        out["whitelistCidr"] = value["whitelist_cidr"]
    if "gateway_bridge_source" in value:
        import capo_mediaconnect.types.update_gateway_bridge_source_request

        out["gatewayBridgeSource"] = (
            capo_mediaconnect.types.update_gateway_bridge_source_request._serialize_json(
                value["gateway_bridge_source"]
            )
        )
    if "ndi_source_settings" in value:
        import capo_mediaconnect.types.ndi_source_settings

        out["ndiSourceSettings"] = (
            capo_mediaconnect.types.ndi_source_settings._serialize_json(
                value["ndi_source_settings"]
            )
        )
    if "router_integration_state" in value:
        import capo_mediaconnect.types.state

        out["routerIntegrationState"] = capo_mediaconnect.types.state._serialize_json(
            value["router_integration_state"]
        )
    if "router_integration_transit_decryption" in value:
        import capo_mediaconnect.types.flow_transit_encryption

        out["routerIntegrationTransitDecryption"] = (
            capo_mediaconnect.types.flow_transit_encryption._serialize_json(
                value["router_integration_transit_decryption"]
            )
        )
    if "rtmp_push_settings" in value:
        import capo_mediaconnect.types.set_rtmp_push_source_settings

        out["rtmpPushSettings"] = (
            capo_mediaconnect.types.set_rtmp_push_source_settings._serialize_json(
                value["rtmp_push_settings"]
            )
        )
    return out
