"""Generated from Smithy shape ``com.amazonaws.entityresolution#GetMatchingJobOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_entityresolution.types.error_details
    import capo_entityresolution.types.job_id
    import capo_entityresolution.types.job_metrics
    import capo_entityresolution.types.job_output_source_config
    import capo_entityresolution.types.job_status


class GetMatchingJobOutput(TypedDict, closed=True):
    job_id: "capo_entityresolution.types.job_id.JobId"
    """<p>The unique identifier of the matching job.</p>"""
    status: "capo_entityresolution.types.job_status.JobStatus"
    """<p>The current status of the job.</p>"""
    start_time: "datetime.datetime"
    """<p>The time at which the job was started.</p>"""
    end_time: NotRequired["datetime.datetime"]
    """<p>The time at which the job has finished.</p>"""
    metrics: NotRequired["capo_entityresolution.types.job_metrics.JobMetrics"]
    """<p>Metrics associated with the execution, specifically total records processed, unique IDs generated, and records the execution skipped.</p>"""
    error_details: NotRequired["capo_entityresolution.types.error_details.ErrorDetails"]
    """<p>An object containing an error message, if there was an error.</p>"""
    output_source_config: NotRequired[
        "capo_entityresolution.types.job_output_source_config.JobOutputSourceConfig"
    ]
    """<p>A list of <code>OutputSource</code> objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMatchingJobOutput:
    out: GetMatchingJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    else:
        out["job_id"] = ""
    if data.get("status") is not None:
        import capo_entityresolution.types.job_status

        out["status"] = capo_entityresolution.types.job_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_entityresolution.types.job_status.JobStatus", ""
        )
    if data.get("startTime") is not None:
        import capo_entityresolution.types._prelude.timestamp

        out["start_time"] = (
            capo_entityresolution.types._prelude.timestamp._deserialize_json(
                data["startTime"]
            )
        )
    else:
        import datetime

        out["start_time"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("endTime") is not None:
        import capo_entityresolution.types._prelude.timestamp

        out["end_time"] = (
            capo_entityresolution.types._prelude.timestamp._deserialize_json(
                data["endTime"]
            )
        )
    if data.get("metrics") is not None:
        import capo_entityresolution.types.job_metrics

        out["metrics"] = capo_entityresolution.types.job_metrics._deserialize_json(
            data["metrics"]
        )
    if data.get("errorDetails") is not None:
        import capo_entityresolution.types.error_details

        out["error_details"] = (
            capo_entityresolution.types.error_details._deserialize_json(
                data["errorDetails"]
            )
        )
    if data.get("outputSourceConfig") is not None:
        import capo_entityresolution.types.job_output_source_config

        out["output_source_config"] = (
            capo_entityresolution.types.job_output_source_config._deserialize_json(
                data["outputSourceConfig"]
            )
        )
    return out
