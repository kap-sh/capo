"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateFlowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.encoding_config
    import capo_mediaconnect.types.flow_arn
    import capo_mediaconnect.types.flow_size
    import capo_mediaconnect.types.monitoring_config
    import capo_mediaconnect.types.ndi_config
    import capo_mediaconnect.types.update_failover_config
    import capo_mediaconnect.types.update_maintenance


class UpdateFlowRequest(TypedDict, closed=True):
    flow_arn: "capo_mediaconnect.types.flow_arn.FlowArn"
    """<p> The Amazon Resource Name (ARN) of the flow that you want to update.</p>"""
    source_failover_config: NotRequired[
        "capo_mediaconnect.types.update_failover_config.UpdateFailoverConfig"
    ]
    """<p> The settings for source failover. </p>"""
    maintenance: NotRequired[
        "capo_mediaconnect.types.update_maintenance.UpdateMaintenance"
    ]
    """<p> The maintenance setting of the flow. </p>"""
    source_monitoring_config: NotRequired[
        "capo_mediaconnect.types.monitoring_config.MonitoringConfig"
    ]
    """<p> The settings for source monitoring. </p>"""
    ndi_config: NotRequired["capo_mediaconnect.types.ndi_config.NdiConfig"]
    """<p> Specifies the configuration settings for a flow's NDI source or output. Required when the flow includes an NDI source or output. </p>"""
    flow_size: NotRequired["capo_mediaconnect.types.flow_size.FlowSize"]
    """<p> Determines the processing capacity and feature set of the flow. </p>"""
    encoding_config: NotRequired[
        "capo_mediaconnect.types.encoding_config.EncodingConfig"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: UpdateFlowRequest) -> dict:
    out: dict = {}
    if "source_failover_config" in value:
        import capo_mediaconnect.types.update_failover_config

        out["sourceFailoverConfig"] = (
            capo_mediaconnect.types.update_failover_config.serialize_json(
                value["source_failover_config"]
            )
        )
    if "maintenance" in value:
        import capo_mediaconnect.types.update_maintenance

        out["maintenance"] = capo_mediaconnect.types.update_maintenance.serialize_json(
            value["maintenance"]
        )
    if "source_monitoring_config" in value:
        import capo_mediaconnect.types.monitoring_config

        out["sourceMonitoringConfig"] = (
            capo_mediaconnect.types.monitoring_config.serialize_json(
                value["source_monitoring_config"]
            )
        )
    if "ndi_config" in value:
        import capo_mediaconnect.types.ndi_config

        out["ndiConfig"] = capo_mediaconnect.types.ndi_config.serialize_json(
            value["ndi_config"]
        )
    if "flow_size" in value:
        import capo_mediaconnect.types.flow_size

        out["flowSize"] = capo_mediaconnect.types.flow_size.serialize_json(
            value["flow_size"]
        )
    if "encoding_config" in value:
        import capo_mediaconnect.types.encoding_config

        out["encodingConfig"] = capo_mediaconnect.types.encoding_config.serialize_json(
            value["encoding_config"]
        )
    return out


def deserialize_json(data: dict) -> UpdateFlowRequest:
    out: UpdateFlowRequest = {}  # type: ignore[typeddict-item]
    if data.get("FlowArn") is not None:
        out["flow_arn"] = data["FlowArn"]
    else:
        out["flow_arn"] = ""
    if data.get("sourceFailoverConfig") is not None:
        import capo_mediaconnect.types.update_failover_config

        out["source_failover_config"] = (
            capo_mediaconnect.types.update_failover_config.deserialize_json(
                data["sourceFailoverConfig"]
            )
        )
    if data.get("maintenance") is not None:
        import capo_mediaconnect.types.update_maintenance

        out["maintenance"] = (
            capo_mediaconnect.types.update_maintenance.deserialize_json(
                data["maintenance"]
            )
        )
    if data.get("sourceMonitoringConfig") is not None:
        import capo_mediaconnect.types.monitoring_config

        out["source_monitoring_config"] = (
            capo_mediaconnect.types.monitoring_config.deserialize_json(
                data["sourceMonitoringConfig"]
            )
        )
    if data.get("ndiConfig") is not None:
        import capo_mediaconnect.types.ndi_config

        out["ndi_config"] = capo_mediaconnect.types.ndi_config.deserialize_json(
            data["ndiConfig"]
        )
    if data.get("flowSize") is not None:
        import capo_mediaconnect.types.flow_size

        out["flow_size"] = capo_mediaconnect.types.flow_size.deserialize_json(
            data["flowSize"]
        )
    if data.get("encodingConfig") is not None:
        import capo_mediaconnect.types.encoding_config

        out["encoding_config"] = (
            capo_mediaconnect.types.encoding_config.deserialize_json(
                data["encodingConfig"]
            )
        )
    return out
