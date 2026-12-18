"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateFlowOutputRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_media_stream_output_configuration_request
    import capo_mediaconnect.types.__list_of_string
    import capo_mediaconnect.types.flow_arn
    import capo_mediaconnect.types.flow_transit_encryption
    import capo_mediaconnect.types.ndi_audio_reference_level
    import capo_mediaconnect.types.ndi_output_timecode_source
    import capo_mediaconnect.types.output_status
    import capo_mediaconnect.types.protocol
    import capo_mediaconnect.types.rtmp_push_output_settings
    import capo_mediaconnect.types.state
    import capo_mediaconnect.types.update_encryption
    import capo_mediaconnect.types.vpc_interface_attachment


class UpdateFlowOutputRequest(TypedDict, closed=True):
    cidr_allow_list: NotRequired[
        "capo_mediaconnect.types.__list_of_string.__listOfString"
    ]
    """<p> The range of IP addresses that should be allowed to initiate output requests to this flow. These IP addresses should be in the form of a Classless Inter-Domain Routing (CIDR) block; for example, 10.0.0.0/16.</p>"""
    description: NotRequired["str"]
    """<p> A description of the output. This description appears only on the MediaConnect console and will not be seen by the end user.</p>"""
    destination: NotRequired["str"]
    """<p> The IP address where you want to send the output.</p>"""
    encryption: NotRequired[
        "capo_mediaconnect.types.update_encryption.UpdateEncryption"
    ]
    """<p> The type of key used for the encryption. If no <code>keyType</code> is provided, the service will use the default setting (static-key). Allowable encryption types: static-key.</p>"""
    flow_arn: "capo_mediaconnect.types.flow_arn.FlowArn"
    """<p> The Amazon Resource Name (ARN) of the flow that is associated with the output that you want to update.</p>"""
    max_latency: NotRequired["int"]
    """<p> The maximum latency in milliseconds. This parameter applies only to RIST-based and Zixi-based streams.</p>"""
    media_stream_output_configurations: NotRequired[
        "capo_mediaconnect.types.__list_of_media_stream_output_configuration_request.__listOfMediaStreamOutputConfigurationRequest"
    ]
    """<p> The media streams that are associated with the output, and the parameters for those associations.</p>"""
    min_latency: NotRequired["int"]
    """<p> The minimum latency in milliseconds for SRT-based streams. In streams that use the SRT protocol, this value that you set on your MediaConnect source or output represents the minimal potential latency of that connection. The latency of the stream is set to the highest number between the sender’s minimum latency and the receiver’s minimum latency.</p>"""
    output_arn: "str"
    """<p> The ARN of the output that you want to update.</p>"""
    port: NotRequired["int"]
    """<p> The port to use when content is distributed to this output.</p>"""
    protocol: NotRequired["capo_mediaconnect.types.protocol.Protocol"]
    """<p> The protocol to use for the output.</p> <note> <p>Elemental MediaConnect no longer supports the Fujitsu QoS protocol. This reference is maintained for legacy purposes only.</p> </note>"""
    remote_id: NotRequired["str"]
    """<p> The remote ID for the Zixi-pull stream.</p>"""
    sender_control_port: NotRequired["int"]
    """<p> The port that the flow uses to send outbound requests to initiate connection with the sender.</p>"""
    sender_ip_address: NotRequired["str"]
    """<p> The IP address that the flow communicates with to initiate connection with the sender.</p>"""
    smoothing_latency: NotRequired["int"]
    """<p> The smoothing latency in milliseconds for RIST, RTP, and RTP-FEC streams.</p>"""
    stream_id: NotRequired["str"]
    """<p> The stream ID that you want to use for this transport. This parameter applies only to Zixi and SRT caller-based streams.</p>"""
    vpc_interface_attachment: NotRequired[
        "capo_mediaconnect.types.vpc_interface_attachment.VpcInterfaceAttachment"
    ]
    """<p> The name of the VPC interface attachment to use for this output.</p>"""
    output_status: NotRequired["capo_mediaconnect.types.output_status.OutputStatus"]
    """<p> An indication of whether the output should transmit data or not. If you don't specify the <code>outputStatus</code> field in your request, MediaConnect leaves the value unchanged.</p>"""
    ndi_program_name: NotRequired["str"]
    """<p> A suffix for the name of the NDI® sender that the flow creates. If a custom name isn't specified, MediaConnect uses the output name. </p>"""
    ndi_speed_hq_quality: NotRequired["int"]
    """<p>A quality setting for the NDI Speed HQ encoder. </p>"""
    router_integration_state: NotRequired["capo_mediaconnect.types.state.State"]
    """<p>Indicates whether to enable or disable router integration for this flow output.</p>"""
    router_integration_transit_encryption: NotRequired[
        "capo_mediaconnect.types.flow_transit_encryption.FlowTransitEncryption"
    ]
    ndi_output_timecode_source: NotRequired[
        "capo_mediaconnect.types.ndi_output_timecode_source.NdiOutputTimecodeSource"
    ]
    """<p>Controls how MediaConnect generates timecodes for NDI output frames. If you don't specify this field, MediaConnect leaves the value unchanged.</p> <ul> <li> <p> <code>EMBEDDED_TIMECODE</code> - Preserves timecodes from the input transport stream. The timecodes must be embedded in the video stream as SEI timing messages. If no embedded timecode is detected, MediaConnect uses the UTC system time instead.</p> </li> <li> <p> <code>UTC_SYSTEM_TIME</code> - Generates timecodes based on the system clock time when each frame is sent.</p> </li> </ul>"""
    ndi_audio_reference_level: NotRequired[
        "capo_mediaconnect.types.ndi_audio_reference_level.NdiAudioReferenceLevel"
    ]
    """<p>The audio reference level of the NDI receiver, in decibels relative to full scale (dBFS). Common values are <code>-20</code> (NDI and SMPTE) and <code>-18</code> (EBU). If you don't specify this field, MediaConnect leaves the value unchanged.</p>"""
    rtmp_push_settings: NotRequired[
        "capo_mediaconnect.types.rtmp_push_output_settings.RtmpPushOutputSettings"
    ]
    """<p>The settings for an output that pushes a stream to a destination using the RTMP (Real-Time Messaging Protocol) protocol, or RTMPS (RTMP over TLS) when TLS encryption is specified.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateFlowOutputRequest) -> dict:
    out: dict = {}
    if "cidr_allow_list" in value:
        import capo_mediaconnect.types.__list_of_string

        out["cidrAllowList"] = capo_mediaconnect.types.__list_of_string.serialize_json(
            value["cidr_allow_list"]
        )
    if "description" in value:
        out["description"] = value["description"]
    if "destination" in value:
        out["destination"] = value["destination"]
    if "encryption" in value:
        import capo_mediaconnect.types.update_encryption

        out["encryption"] = capo_mediaconnect.types.update_encryption.serialize_json(
            value["encryption"]
        )
    if "max_latency" in value:
        out["maxLatency"] = value["max_latency"]
    if "media_stream_output_configurations" in value:
        import capo_mediaconnect.types.__list_of_media_stream_output_configuration_request

        out["mediaStreamOutputConfigurations"] = (
            capo_mediaconnect.types.__list_of_media_stream_output_configuration_request.serialize_json(
                value["media_stream_output_configurations"]
            )
        )
    if "min_latency" in value:
        out["minLatency"] = value["min_latency"]
    if "port" in value:
        out["port"] = value["port"]
    if "protocol" in value:
        import capo_mediaconnect.types.protocol

        out["protocol"] = capo_mediaconnect.types.protocol.serialize_json(
            value["protocol"]
        )
    if "remote_id" in value:
        out["remoteId"] = value["remote_id"]
    if "sender_control_port" in value:
        out["senderControlPort"] = value["sender_control_port"]
    if "sender_ip_address" in value:
        out["senderIpAddress"] = value["sender_ip_address"]
    if "smoothing_latency" in value:
        out["smoothingLatency"] = value["smoothing_latency"]
    if "stream_id" in value:
        out["streamId"] = value["stream_id"]
    if "vpc_interface_attachment" in value:
        import capo_mediaconnect.types.vpc_interface_attachment

        out["vpcInterfaceAttachment"] = (
            capo_mediaconnect.types.vpc_interface_attachment.serialize_json(
                value["vpc_interface_attachment"]
            )
        )
    if "output_status" in value:
        import capo_mediaconnect.types.output_status

        out["outputStatus"] = capo_mediaconnect.types.output_status.serialize_json(
            value["output_status"]
        )
    if "ndi_program_name" in value:
        out["ndiProgramName"] = value["ndi_program_name"]
    if "ndi_speed_hq_quality" in value:
        out["ndiSpeedHqQuality"] = value["ndi_speed_hq_quality"]
    if "router_integration_state" in value:
        import capo_mediaconnect.types.state

        out["routerIntegrationState"] = capo_mediaconnect.types.state.serialize_json(
            value["router_integration_state"]
        )
    if "router_integration_transit_encryption" in value:
        import capo_mediaconnect.types.flow_transit_encryption

        out["routerIntegrationTransitEncryption"] = (
            capo_mediaconnect.types.flow_transit_encryption.serialize_json(
                value["router_integration_transit_encryption"]
            )
        )
    if "ndi_output_timecode_source" in value:
        import capo_mediaconnect.types.ndi_output_timecode_source

        out["ndiOutputTimecodeSource"] = (
            capo_mediaconnect.types.ndi_output_timecode_source.serialize_json(
                value["ndi_output_timecode_source"]
            )
        )
    if "ndi_audio_reference_level" in value:
        out["ndiAudioReferenceLevel"] = value["ndi_audio_reference_level"]
    if "rtmp_push_settings" in value:
        import capo_mediaconnect.types.rtmp_push_output_settings

        out["rtmpPushSettings"] = (
            capo_mediaconnect.types.rtmp_push_output_settings.serialize_json(
                value["rtmp_push_settings"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateFlowOutputRequest:
    out: UpdateFlowOutputRequest = {}  # type: ignore[typeddict-item]
    if data.get("cidrAllowList") is not None:
        import capo_mediaconnect.types.__list_of_string

        out["cidr_allow_list"] = (
            capo_mediaconnect.types.__list_of_string.deserialize_json(
                data["cidrAllowList"]
            )
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("destination") is not None:
        out["destination"] = data["destination"]
    if data.get("encryption") is not None:
        import capo_mediaconnect.types.update_encryption

        out["encryption"] = capo_mediaconnect.types.update_encryption.deserialize_json(
            data["encryption"]
        )
    if data.get("FlowArn") is not None:
        out["flow_arn"] = data["FlowArn"]
    else:
        out["flow_arn"] = ""
    if data.get("maxLatency") is not None:
        out["max_latency"] = data["maxLatency"]
    if data.get("mediaStreamOutputConfigurations") is not None:
        import capo_mediaconnect.types.__list_of_media_stream_output_configuration_request

        out["media_stream_output_configurations"] = (
            capo_mediaconnect.types.__list_of_media_stream_output_configuration_request.deserialize_json(
                data["mediaStreamOutputConfigurations"]
            )
        )
    if data.get("minLatency") is not None:
        out["min_latency"] = data["minLatency"]
    if data.get("OutputArn") is not None:
        out["output_arn"] = data["OutputArn"]
    else:
        out["output_arn"] = ""
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("protocol") is not None:
        import capo_mediaconnect.types.protocol

        out["protocol"] = capo_mediaconnect.types.protocol.deserialize_json(
            data["protocol"]
        )
    if data.get("remoteId") is not None:
        out["remote_id"] = data["remoteId"]
    if data.get("senderControlPort") is not None:
        out["sender_control_port"] = data["senderControlPort"]
    if data.get("senderIpAddress") is not None:
        out["sender_ip_address"] = data["senderIpAddress"]
    if data.get("smoothingLatency") is not None:
        out["smoothing_latency"] = data["smoothingLatency"]
    if data.get("streamId") is not None:
        out["stream_id"] = data["streamId"]
    if data.get("vpcInterfaceAttachment") is not None:
        import capo_mediaconnect.types.vpc_interface_attachment

        out["vpc_interface_attachment"] = (
            capo_mediaconnect.types.vpc_interface_attachment.deserialize_json(
                data["vpcInterfaceAttachment"]
            )
        )
    if data.get("outputStatus") is not None:
        import capo_mediaconnect.types.output_status

        out["output_status"] = capo_mediaconnect.types.output_status.deserialize_json(
            data["outputStatus"]
        )
    if data.get("ndiProgramName") is not None:
        out["ndi_program_name"] = data["ndiProgramName"]
    if data.get("ndiSpeedHqQuality") is not None:
        out["ndi_speed_hq_quality"] = data["ndiSpeedHqQuality"]
    if data.get("routerIntegrationState") is not None:
        import capo_mediaconnect.types.state

        out["router_integration_state"] = (
            capo_mediaconnect.types.state.deserialize_json(
                data["routerIntegrationState"]
            )
        )
    if data.get("routerIntegrationTransitEncryption") is not None:
        import capo_mediaconnect.types.flow_transit_encryption

        out["router_integration_transit_encryption"] = (
            capo_mediaconnect.types.flow_transit_encryption.deserialize_json(
                data["routerIntegrationTransitEncryption"]
            )
        )
    if data.get("ndiOutputTimecodeSource") is not None:
        import capo_mediaconnect.types.ndi_output_timecode_source

        out["ndi_output_timecode_source"] = (
            capo_mediaconnect.types.ndi_output_timecode_source.deserialize_json(
                data["ndiOutputTimecodeSource"]
            )
        )
    if data.get("ndiAudioReferenceLevel") is not None:
        out["ndi_audio_reference_level"] = data["ndiAudioReferenceLevel"]
    if data.get("rtmpPushSettings") is not None:
        import capo_mediaconnect.types.rtmp_push_output_settings

        out["rtmp_push_settings"] = (
            capo_mediaconnect.types.rtmp_push_output_settings.deserialize_json(
                data["rtmpPushSettings"]
            )
        )
    return out
