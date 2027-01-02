"""Generated from Smithy shape ``com.amazonaws.sagemaker#GetDeviceFleetReportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.agent_versions
    import capo_sagemaker.types.device_fleet_arn
    import capo_sagemaker.types.device_fleet_description
    import capo_sagemaker.types.device_stats
    import capo_sagemaker.types.edge_model_stats
    import capo_sagemaker.types.edge_output_config
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.timestamp


class GetDeviceFleetReportResponse(TypedDict, closed=True):
    device_fleet_arn: NotRequired[
        "capo_sagemaker.types.device_fleet_arn.DeviceFleetArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the device.</p>"""
    device_fleet_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the fleet.</p>"""
    output_config: NotRequired[
        "capo_sagemaker.types.edge_output_config.EdgeOutputConfig"
    ]
    """<p>The output configuration for storing sample data collected by the fleet.</p>"""
    description: NotRequired[
        "capo_sagemaker.types.device_fleet_description.DeviceFleetDescription"
    ]
    """<p>Description of the fleet.</p>"""
    report_generated: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Timestamp of when the report was generated.</p>"""
    device_stats: NotRequired["capo_sagemaker.types.device_stats.DeviceStats"]
    """<p>Status of devices.</p>"""
    agent_versions: NotRequired["capo_sagemaker.types.agent_versions.AgentVersions"]
    """<p>The versions of Edge Manager agent deployed on the fleet.</p>"""
    model_stats: NotRequired["capo_sagemaker.types.edge_model_stats.EdgeModelStats"]
    """<p>Status of model on device.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDeviceFleetReportResponse:
    out: GetDeviceFleetReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeviceFleetArn") is not None:
        out["device_fleet_arn"] = data["DeviceFleetArn"]
    if data.get("DeviceFleetName") is not None:
        out["device_fleet_name"] = data["DeviceFleetName"]
    if data.get("OutputConfig") is not None:
        import capo_sagemaker.types.edge_output_config

        out["output_config"] = (
            capo_sagemaker.types.edge_output_config._deserialize_aws_json_1_1(
                data["OutputConfig"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ReportGenerated") is not None:
        import capo_sagemaker.types.timestamp

        out["report_generated"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["ReportGenerated"]
            )
        )
    if data.get("DeviceStats") is not None:
        import capo_sagemaker.types.device_stats

        out["device_stats"] = (
            capo_sagemaker.types.device_stats._deserialize_aws_json_1_1(
                data["DeviceStats"]
            )
        )
    if data.get("AgentVersions") is not None:
        import capo_sagemaker.types.agent_versions

        out["agent_versions"] = (
            capo_sagemaker.types.agent_versions._deserialize_aws_json_1_1(
                data["AgentVersions"]
            )
        )
    if data.get("ModelStats") is not None:
        import capo_sagemaker.types.edge_model_stats

        out["model_stats"] = (
            capo_sagemaker.types.edge_model_stats._deserialize_aws_json_1_1(
                data["ModelStats"]
            )
        )
    return out
