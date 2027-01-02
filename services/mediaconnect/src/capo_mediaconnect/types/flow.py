"""Generated from Smithy shape ``com.amazonaws.mediaconnect#Flow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_entitlement
    import capo_mediaconnect.types.__list_of_media_stream
    import capo_mediaconnect.types.__list_of_output
    import capo_mediaconnect.types.__list_of_source
    import capo_mediaconnect.types.__list_of_vpc_interface
    import capo_mediaconnect.types.encoding_config
    import capo_mediaconnect.types.failover_config
    import capo_mediaconnect.types.flow_size
    import capo_mediaconnect.types.maintenance
    import capo_mediaconnect.types.monitoring_config
    import capo_mediaconnect.types.ndi_config
    import capo_mediaconnect.types.source
    import capo_mediaconnect.types.status


class Flow(TypedDict, closed=True):
    availability_zone: NotRequired["str"]
    """<p> The Availability Zone that you want to create the flow in. These options are limited to the Availability Zones within the current Amazon Web Services Region.</p>"""
    description: NotRequired["str"]
    """<p> A description of the flow. This value is not used or seen outside of the current MediaConnect account.</p>"""
    egress_ip: NotRequired["str"]
    """<p> The IP address from which video will be sent to output destinations.</p>"""
    entitlements: NotRequired[
        "capo_mediaconnect.types.__list_of_entitlement.__listOfEntitlement"
    ]
    """<p> The entitlements in this flow.</p>"""
    flow_arn: NotRequired["str"]
    """<p> The Amazon Resource Name (ARN) of the flow.</p>"""
    media_streams: NotRequired[
        "capo_mediaconnect.types.__list_of_media_stream.__listOfMediaStream"
    ]
    """<p> The media streams that are associated with the flow. After you associate a media stream with a source, you can also associate it with outputs on the flow.</p>"""
    name: NotRequired["str"]
    """<p> The name of the flow.</p>"""
    outputs: NotRequired["capo_mediaconnect.types.__list_of_output.__listOfOutput"]
    """<p> The outputs in this flow.</p>"""
    source: NotRequired["capo_mediaconnect.types.source.Source"]
    """<p> The source for the flow. </p>"""
    source_failover_config: NotRequired[
        "capo_mediaconnect.types.failover_config.FailoverConfig"
    ]
    """<p> The settings for the source failover. </p>"""
    sources: NotRequired["capo_mediaconnect.types.__list_of_source.__listOfSource"]
    """<p>The settings for the sources that are assigned to the flow. </p>"""
    status: NotRequired["capo_mediaconnect.types.status.Status"]
    """<p> The current status of the flow.</p>"""
    vpc_interfaces: NotRequired[
        "capo_mediaconnect.types.__list_of_vpc_interface.__listOfVpcInterface"
    ]
    """<p> The VPC Interfaces for this flow.</p>"""
    maintenance: NotRequired["capo_mediaconnect.types.maintenance.Maintenance"]
    """<p> The maintenance settings for the flow. </p>"""
    source_monitoring_config: NotRequired[
        "capo_mediaconnect.types.monitoring_config.MonitoringConfig"
    ]
    """<p> The settings for source monitoring. </p>"""
    flow_size: NotRequired["capo_mediaconnect.types.flow_size.FlowSize"]
    """<p> Determines the processing capacity and feature set of the flow. </p>"""
    ndi_config: NotRequired["capo_mediaconnect.types.ndi_config.NdiConfig"]
    """<p>Specifies the configuration settings for a flow's NDI source or output. Required when the flow includes an NDI source or output.</p>"""
    encoding_config: NotRequired[
        "capo_mediaconnect.types.encoding_config.EncodingConfig"
    ]
    """<p> The encoding configuration to apply to the NDI® source when transcoding it to a transport stream for downstream distribution. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Flow:
    out: Flow = {}  # type: ignore[typeddict-item]
    if data.get("availabilityZone") is not None:
        out["availability_zone"] = data["availabilityZone"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("egressIp") is not None:
        out["egress_ip"] = data["egressIp"]
    if data.get("entitlements") is not None:
        import capo_mediaconnect.types.__list_of_entitlement

        out["entitlements"] = (
            capo_mediaconnect.types.__list_of_entitlement._deserialize_json(
                data["entitlements"]
            )
        )
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("mediaStreams") is not None:
        import capo_mediaconnect.types.__list_of_media_stream

        out["media_streams"] = (
            capo_mediaconnect.types.__list_of_media_stream._deserialize_json(
                data["mediaStreams"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("outputs") is not None:
        import capo_mediaconnect.types.__list_of_output

        out["outputs"] = capo_mediaconnect.types.__list_of_output._deserialize_json(
            data["outputs"]
        )
    if data.get("source") is not None:
        import capo_mediaconnect.types.source

        out["source"] = capo_mediaconnect.types.source._deserialize_json(data["source"])
    if data.get("sourceFailoverConfig") is not None:
        import capo_mediaconnect.types.failover_config

        out["source_failover_config"] = (
            capo_mediaconnect.types.failover_config._deserialize_json(
                data["sourceFailoverConfig"]
            )
        )
    if data.get("sources") is not None:
        import capo_mediaconnect.types.__list_of_source

        out["sources"] = capo_mediaconnect.types.__list_of_source._deserialize_json(
            data["sources"]
        )
    if data.get("status") is not None:
        import capo_mediaconnect.types.status

        out["status"] = capo_mediaconnect.types.status._deserialize_json(data["status"])
    if data.get("vpcInterfaces") is not None:
        import capo_mediaconnect.types.__list_of_vpc_interface

        out["vpc_interfaces"] = (
            capo_mediaconnect.types.__list_of_vpc_interface._deserialize_json(
                data["vpcInterfaces"]
            )
        )
    if data.get("maintenance") is not None:
        import capo_mediaconnect.types.maintenance

        out["maintenance"] = capo_mediaconnect.types.maintenance._deserialize_json(
            data["maintenance"]
        )
    if data.get("sourceMonitoringConfig") is not None:
        import capo_mediaconnect.types.monitoring_config

        out["source_monitoring_config"] = (
            capo_mediaconnect.types.monitoring_config._deserialize_json(
                data["sourceMonitoringConfig"]
            )
        )
    if data.get("flowSize") is not None:
        import capo_mediaconnect.types.flow_size

        out["flow_size"] = capo_mediaconnect.types.flow_size._deserialize_json(
            data["flowSize"]
        )
    if data.get("ndiConfig") is not None:
        import capo_mediaconnect.types.ndi_config

        out["ndi_config"] = capo_mediaconnect.types.ndi_config._deserialize_json(
            data["ndiConfig"]
        )
    if data.get("encodingConfig") is not None:
        import capo_mediaconnect.types.encoding_config

        out["encoding_config"] = (
            capo_mediaconnect.types.encoding_config._deserialize_json(
                data["encodingConfig"]
            )
        )
    return out
