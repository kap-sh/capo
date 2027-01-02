"""Generated from Smithy shape ``com.amazonaws.mediaconnect#AddOutputRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_media_stream_output_configuration_request
    import capo_mediaconnect.types.__list_of_string
    import capo_mediaconnect.types.__map_of_string
    import capo_mediaconnect.types.encryption
    import capo_mediaconnect.types.flow_transit_encryption
    import capo_mediaconnect.types.ndi_audio_reference_level
    import capo_mediaconnect.types.ndi_output_timecode_source
    import capo_mediaconnect.types.output_status
    import capo_mediaconnect.types.protocol
    import capo_mediaconnect.types.rtmp_push_output_settings
    import capo_mediaconnect.types.state
    import capo_mediaconnect.types.vpc_interface_attachment


class AddOutputRequest(TypedDict, closed=True):
    cidr_allow_list: NotRequired[
        "capo_mediaconnect.types.__list_of_string.__listOfString"
    ]
    """<p> The range of IP addresses that should be allowed to initiate output requests to this flow. These IP addresses should be in the form of a Classless Inter-Domain Routing (CIDR) block; for example, 10.0.0.0/16.</p>"""
    description: NotRequired["str"]
    """<p> A description of the output. This description appears only on the Audit Manager console and will not be seen by the end user.</p>"""
    destination: NotRequired["str"]
    """<p> The IP address from which video will be sent to output destinations.</p>"""
    encryption: NotRequired["capo_mediaconnect.types.encryption.Encryption"]
    """<p> The type of key used for the encryption. If no keyType is provided, the service will use the default setting (static-key). Allowable encryption types: static-key.</p>"""
    max_latency: NotRequired["int"]
    """<p> The maximum latency in milliseconds. This parameter applies only to RIST-based and Zixi-based streams.</p>"""
    media_stream_output_configurations: NotRequired[
        "capo_mediaconnect.types.__list_of_media_stream_output_configuration_request.__listOfMediaStreamOutputConfigurationRequest"
    ]
    """<p> The media streams that are associated with the output, and the parameters for those associations.</p>"""
    min_latency: NotRequired["int"]
    """<p> The minimum latency in milliseconds for SRT-based streams. In streams that use the SRT protocol, this value that you set on your MediaConnect source or output represents the minimal potential latency of that connection. The latency of the stream is set to the highest number between the sender’s minimum latency and the receiver’s minimum latency.</p>"""
    name: NotRequired["str"]
    """<p> The name of the output. This value must be unique within the current flow.</p>"""
    port: NotRequired["int"]
    """<p> The port to use when content is distributed to this output.</p>"""
    protocol: NotRequired["capo_mediaconnect.types.protocol.Protocol"]
    """<p> The protocol to use for the output.</p> <note> <p>Elemental MediaConnect no longer supports the Fujitsu QoS protocol. This reference is maintained for legacy purposes only.</p> </note>"""
    remote_id: NotRequired["str"]
    """<p> The remote ID for the Zixi-pull output stream.</p>"""
    sender_control_port: NotRequired["int"]
    """<p> The port that the flow uses to send outbound requests to initiate connection with the sender.</p>"""
    smoothing_latency: NotRequired["int"]
    """<p> The smoothing latency in milliseconds for RIST, RTP, and RTP-FEC streams.</p>"""
    stream_id: NotRequired["str"]
    """<p> The stream ID that you want to use for this transport. This parameter applies only to Zixi and SRT caller-based streams.</p>"""
    vpc_interface_attachment: NotRequired[
        "capo_mediaconnect.types.vpc_interface_attachment.VpcInterfaceAttachment"
    ]
    """<p> The name of the VPC interface attachment to use for this output.</p>"""
    output_status: NotRequired["capo_mediaconnect.types.output_status.OutputStatus"]
    """<p> An indication of whether the new output should be enabled or disabled as soon as it is created. If you don't specify the outputStatus field in your request, MediaConnect sets it to ENABLED.</p>"""
    ndi_speed_hq_quality: NotRequired["int"]
    """<p>A quality setting for the NDI Speed HQ encoder. </p>"""
    ndi_program_name: NotRequired["str"]
    """<p> A suffix for the name of the NDI® sender that the flow creates. If a custom name isn't specified, MediaConnect uses the output name. </p>"""
    output_tags: NotRequired["capo_mediaconnect.types.__map_of_string.__mapOfString"]
    """<p> The key-value pairs that can be used to tag and organize the output. </p>"""
    router_integration_state: NotRequired["capo_mediaconnect.types.state.State"]
    """<p>Indicates whether to enable or disable router integration when creating a new flow output.</p>"""
    router_integration_transit_encryption: NotRequired[
        "capo_mediaconnect.types.flow_transit_encryption.FlowTransitEncryption"
    ]
    ndi_output_timecode_source: NotRequired[
        "capo_mediaconnect.types.ndi_output_timecode_source.NdiOutputTimecodeSource"
    ]
    """<p>Controls how MediaConnect generates timecodes for NDI output frames. If you don't specify this field, MediaConnect uses <code>EMBEDDED_TIMECODE</code>.</p> <ul> <li> <p> <code>EMBEDDED_TIMECODE</code> (default) - Preserves timecodes from the input transport stream. The timecodes must be embedded in the video stream as SEI timing messages. If no embedded timecode is detected, MediaConnect uses the UTC system time instead.</p> </li> <li> <p> <code>UTC_SYSTEM_TIME</code> - Generates timecodes based on the system clock time when each frame is sent.</p> </li> </ul>"""
    ndi_audio_reference_level: NotRequired[
        "capo_mediaconnect.types.ndi_audio_reference_level.NdiAudioReferenceLevel"
    ]
    """<p>The audio reference level of the NDI receiver, in decibels relative to full scale (dBFS). Common values are <code>-20</code> (NDI and SMPTE) and <code>-18</code> (EBU). If you don't specify this field, MediaConnect uses <code>-20</code>.</p>"""
    rtmp_push_settings: NotRequired[
        "capo_mediaconnect.types.rtmp_push_output_settings.RtmpPushOutputSettings"
    ]
    """<p>The settings for an output that pushes a stream to a destination using the RTMP (Real-Time Messaging Protocol) protocol, or RTMPS (RTMP over TLS) when TLS encryption is specified.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AddOutputRequest) -> dict:
    out: dict = {}
    if "cidr_allow_list" in value:
        import capo_mediaconnect.types.__list_of_string

        out["cidrAllowList"] = capo_mediaconnect.types.__list_of_string._serialize_json(
            value["cidr_allow_list"]
        )
    if "description" in value:
        out["description"] = value["description"]
    if "destination" in value:
        out["destination"] = value["destination"]
    if "encryption" in value:
        import capo_mediaconnect.types.encryption

        out["encryption"] = capo_mediaconnect.types.encryption._serialize_json(
            value["encryption"]
        )
    if "max_latency" in value:
        out["maxLatency"] = value["max_latency"]
    if "media_stream_output_configurations" in value:
        import capo_mediaconnect.types.__list_of_media_stream_output_configuration_request

        out["mediaStreamOutputConfigurations"] = (
            capo_mediaconnect.types.__list_of_media_stream_output_configuration_request._serialize_json(
                value["media_stream_output_configurations"]
            )
        )
    if "min_latency" in value:
        out["minLatency"] = value["min_latency"]
    if "name" in value:
        out["name"] = value["name"]
    if "port" in value:
        out["port"] = value["port"]
    if "protocol" in value:
        import capo_mediaconnect.types.protocol

        out["protocol"] = capo_mediaconnect.types.protocol._serialize_json(
            value["protocol"]
        )
    if "remote_id" in value:
        out["remoteId"] = value["remote_id"]
    if "sender_control_port" in value:
        out["senderControlPort"] = value["sender_control_port"]
    if "smoothing_latency" in value:
        out["smoothingLatency"] = value["smoothing_latency"]
    if "stream_id" in value:
        out["streamId"] = value["stream_id"]
    if "vpc_interface_attachment" in value:
        import capo_mediaconnect.types.vpc_interface_attachment

        out["vpcInterfaceAttachment"] = (
            capo_mediaconnect.types.vpc_interface_attachment._serialize_json(
                value["vpc_interface_attachment"]
            )
        )
    if "output_status" in value:
        import capo_mediaconnect.types.output_status

        out["outputStatus"] = capo_mediaconnect.types.output_status._serialize_json(
            value["output_status"]
        )
    if "ndi_speed_hq_quality" in value:
        out["ndiSpeedHqQuality"] = value["ndi_speed_hq_quality"]
    if "ndi_program_name" in value:
        out["ndiProgramName"] = value["ndi_program_name"]
    if "output_tags" in value:
        import capo_mediaconnect.types.__map_of_string

        out["outputTags"] = capo_mediaconnect.types.__map_of_string._serialize_json(
            value["output_tags"]
        )
    if "router_integration_state" in value:
        import capo_mediaconnect.types.state

        out["routerIntegrationState"] = capo_mediaconnect.types.state._serialize_json(
            value["router_integration_state"]
        )
    if "router_integration_transit_encryption" in value:
        import capo_mediaconnect.types.flow_transit_encryption

        out["routerIntegrationTransitEncryption"] = (
            capo_mediaconnect.types.flow_transit_encryption._serialize_json(
                value["router_integration_transit_encryption"]
            )
        )
    if "ndi_output_timecode_source" in value:
        import capo_mediaconnect.types.ndi_output_timecode_source

        out["ndiOutputTimecodeSource"] = (
            capo_mediaconnect.types.ndi_output_timecode_source._serialize_json(
                value["ndi_output_timecode_source"]
            )
        )
    if "ndi_audio_reference_level" in value:
        out["ndiAudioReferenceLevel"] = value["ndi_audio_reference_level"]
    if "rtmp_push_settings" in value:
        import capo_mediaconnect.types.rtmp_push_output_settings

        out["rtmpPushSettings"] = (
            capo_mediaconnect.types.rtmp_push_output_settings._serialize_json(
                value["rtmp_push_settings"]
            )
        )
    return out
