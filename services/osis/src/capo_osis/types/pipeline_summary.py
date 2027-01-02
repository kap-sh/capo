"""Generated from Smithy shape ``com.amazonaws.osis#PipelineSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.pipeline_arn
    import capo_osis.types.pipeline_destination_list
    import capo_osis.types.pipeline_name
    import capo_osis.types.pipeline_status
    import capo_osis.types.pipeline_status_reason
    import capo_osis.types.pipeline_units
    import capo_osis.types.tag_list
    import capo_osis.types.timestamp


class PipelineSummary(TypedDict, closed=True):
    status: NotRequired["capo_osis.types.pipeline_status.PipelineStatus"]
    """<p>The current status of the pipeline.</p>"""
    status_reason: NotRequired[
        "capo_osis.types.pipeline_status_reason.PipelineStatusReason"
    ]
    pipeline_name: NotRequired["capo_osis.types.pipeline_name.PipelineName"]
    """<p>The name of the pipeline.</p>"""
    pipeline_arn: NotRequired["capo_osis.types.pipeline_arn.PipelineArn"]
    """<p>The Amazon Resource Name (ARN) of the pipeline.</p>"""
    min_units: NotRequired["capo_osis.types.pipeline_units.PipelineUnits"]
    """<p>The minimum pipeline capacity, in Ingestion Compute Units (ICUs).</p>"""
    max_units: NotRequired["capo_osis.types.pipeline_units.PipelineUnits"]
    """<p>The maximum pipeline capacity, in Ingestion Compute Units (ICUs).</p>"""
    created_at: NotRequired["capo_osis.types.timestamp.Timestamp"]
    """<p>The date and time when the pipeline was created.</p>"""
    last_updated_at: NotRequired["capo_osis.types.timestamp.Timestamp"]
    """<p>The date and time when the pipeline was last updated.</p>"""
    destinations: NotRequired[
        "capo_osis.types.pipeline_destination_list.PipelineDestinationList"
    ]
    """<p>A list of destinations to which the pipeline writes data.</p>"""
    tags: NotRequired["capo_osis.types.tag_list.TagList"]
    """<p>A list of tags associated with the given pipeline.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PipelineSummary:
    out: PipelineSummary = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_osis.types.pipeline_status

        out["status"] = capo_osis.types.pipeline_status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusReason") is not None:
        import capo_osis.types.pipeline_status_reason

        out["status_reason"] = capo_osis.types.pipeline_status_reason._deserialize_json(
            data["StatusReason"]
        )
    if data.get("PipelineName") is not None:
        out["pipeline_name"] = data["PipelineName"]
    if data.get("PipelineArn") is not None:
        out["pipeline_arn"] = data["PipelineArn"]
    if data.get("MinUnits") is not None:
        out["min_units"] = data["MinUnits"]
    if data.get("MaxUnits") is not None:
        out["max_units"] = data["MaxUnits"]
    if data.get("CreatedAt") is not None:
        import capo_osis.types.timestamp

        out["created_at"] = capo_osis.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("LastUpdatedAt") is not None:
        import capo_osis.types.timestamp

        out["last_updated_at"] = capo_osis.types.timestamp._deserialize_json(
            data["LastUpdatedAt"]
        )
    if data.get("Destinations") is not None:
        import capo_osis.types.pipeline_destination_list

        out["destinations"] = (
            capo_osis.types.pipeline_destination_list._deserialize_json(
                data["Destinations"]
            )
        )
    if data.get("Tags") is not None:
        import capo_osis.types.tag_list

        out["tags"] = capo_osis.types.tag_list._deserialize_json(data["Tags"])
    return out
