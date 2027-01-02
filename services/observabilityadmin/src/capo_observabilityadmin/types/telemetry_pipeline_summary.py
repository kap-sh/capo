"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#TelemetryPipelineSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.configuration_summary
    import capo_observabilityadmin.types.resource_arn
    import capo_observabilityadmin.types.tag_map_output
    import capo_observabilityadmin.types.telemetry_pipeline_name
    import capo_observabilityadmin.types.telemetry_pipeline_status


class TelemetryPipelineSummary(TypedDict, closed=True):
    created_time_stamp: NotRequired["int"]
    """<p>The timestamp when the telemetry pipeline was created.</p>"""
    last_update_time_stamp: NotRequired["int"]
    """<p>The timestamp when the telemetry pipeline was last updated.</p>"""
    arn: NotRequired["capo_observabilityadmin.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the telemetry pipeline.</p>"""
    name: NotRequired[
        "capo_observabilityadmin.types.telemetry_pipeline_name.TelemetryPipelineName"
    ]
    """<p>The name of the telemetry pipeline.</p>"""
    status: NotRequired[
        "capo_observabilityadmin.types.telemetry_pipeline_status.TelemetryPipelineStatus"
    ]
    """<p>The current status of the telemetry pipeline.</p>"""
    tags: NotRequired["capo_observabilityadmin.types.tag_map_output.TagMapOutput"]
    """<p>The key-value pairs associated with the telemetry pipeline resource.</p>"""
    configuration_summary: NotRequired[
        "capo_observabilityadmin.types.configuration_summary.ConfigurationSummary"
    ]
    """<p>A summary of the pipeline configuration components.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TelemetryPipelineSummary:
    out: TelemetryPipelineSummary = {}  # type: ignore[typeddict-item]
    if data.get("CreatedTimeStamp") is not None:
        out["created_time_stamp"] = data["CreatedTimeStamp"]
    if data.get("LastUpdateTimeStamp") is not None:
        out["last_update_time_stamp"] = data["LastUpdateTimeStamp"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_observabilityadmin.types.telemetry_pipeline_status

        out["status"] = (
            capo_observabilityadmin.types.telemetry_pipeline_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("Tags") is not None:
        import capo_observabilityadmin.types.tag_map_output

        out["tags"] = capo_observabilityadmin.types.tag_map_output._deserialize_json(
            data["Tags"]
        )
    if data.get("ConfigurationSummary") is not None:
        import capo_observabilityadmin.types.configuration_summary

        out["configuration_summary"] = (
            capo_observabilityadmin.types.configuration_summary._deserialize_json(
                data["ConfigurationSummary"]
            )
        )
    return out
