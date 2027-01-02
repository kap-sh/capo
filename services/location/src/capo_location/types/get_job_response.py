"""Generated from Smithy shape ``com.amazonaws.location#GetJobResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_location.errors import DeserializationError

if TYPE_CHECKING:
    import capo_location.types.geo_arn
    import capo_location.types.iam_role_arn
    import capo_location.types.job_action
    import capo_location.types.job_action_options
    import capo_location.types.job_error
    import capo_location.types.job_id
    import capo_location.types.job_input_options
    import capo_location.types.job_output_options
    import capo_location.types.job_status
    import capo_location.types.resource_name
    import capo_location.types.tag_map
    import capo_location.types.timestamp


class GetJobResponse(TypedDict, closed=True):
    action: "capo_location.types.job_action.JobAction"
    """<p>Action performed by the job.</p>"""
    action_options: NotRequired[
        "capo_location.types.job_action_options.JobActionOptions"
    ]
    """<p>Additional options for configuring job action parameters.</p>"""
    created_at: "capo_location.types.timestamp.Timestamp"
    """<p>Job creation time in <a href="https://www.iso.org/iso-8601-date-and-time-format.html">ISO 8601</a> format: <code>YYYY-MM-DDThh:mm:ss.sss</code>.</p>"""
    ended_at: NotRequired["capo_location.types.timestamp.Timestamp"]
    """<p>Job completion time in <a href="https://www.iso.org/iso-8601-date-and-time-format.html">ISO 8601</a> format: <code>YYYY-MM-DDThh:mm:ss.sss</code>. Only returned for jobs in a terminal status: <code>Completed</code> | <code>Failed</code> | <code>Cancelled</code>.</p>"""
    error: NotRequired["capo_location.types.job_error.JobError"]
    """<p>Error information if the job failed.</p>"""
    execution_role_arn: "capo_location.types.iam_role_arn.IamRoleArn"
    """<p>IAM role used for permissions when running the job.</p>"""
    input_options: "capo_location.types.job_input_options.JobInputOptions"
    """<p>Input configuration.</p>"""
    job_arn: "capo_location.types.geo_arn.GeoArn"
    """<p>Amazon Resource Name (ARN) of the specified job.</p>"""
    job_id: "capo_location.types.job_id.JobId"
    """<p>Unique job identifier.</p>"""
    name: NotRequired["capo_location.types.resource_name.ResourceName"]
    """<p>Job name (if provided during creation).</p>"""
    output_options: "capo_location.types.job_output_options.JobOutputOptions"
    """<p>Output configuration.</p>"""
    status: "capo_location.types.job_status.JobStatus"
    """<p>Current job status.</p>"""
    updated_at: "capo_location.types.timestamp.Timestamp"
    """<p>Last update time in <a href="https://www.iso.org/iso-8601-date-and-time-format.html">ISO 8601</a> format: <code>YYYY-MM-DDThh:mm:ss.sss</code>.</p>"""
    tags: NotRequired["capo_location.types.tag_map.TagMap"]
    """<p>Tags and corresponding values associated with the specified job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetJobResponse:
    out: GetJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("Action") is not None:
        out["action"] = data["Action"]
    else:
        out["action"] = ""
    if data.get("ActionOptions") is not None:
        import capo_location.types.job_action_options

        out["action_options"] = (
            capo_location.types.job_action_options._deserialize_json(
                data["ActionOptions"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_location.types.timestamp

        out["created_at"] = capo_location.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("EndedAt") is not None:
        import capo_location.types.timestamp

        out["ended_at"] = capo_location.types.timestamp._deserialize_json(
            data["EndedAt"]
        )
    if data.get("Error") is not None:
        import capo_location.types.job_error

        out["error"] = capo_location.types.job_error._deserialize_json(data["Error"])
    if data.get("ExecutionRoleArn") is not None:
        out["execution_role_arn"] = data["ExecutionRoleArn"]
    else:
        out["execution_role_arn"] = ""
    if data.get("InputOptions") is not None:
        import capo_location.types.job_input_options

        out["input_options"] = capo_location.types.job_input_options._deserialize_json(
            data["InputOptions"]
        )
    else:
        raise DeserializationError("GetJobResponse.input_options required")
    if data.get("JobArn") is not None:
        out["job_arn"] = data["JobArn"]
    else:
        out["job_arn"] = ""
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    else:
        out["job_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("OutputOptions") is not None:
        import capo_location.types.job_output_options

        out["output_options"] = (
            capo_location.types.job_output_options._deserialize_json(
                data["OutputOptions"]
            )
        )
    else:
        raise DeserializationError("GetJobResponse.output_options required")
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    else:
        out["status"] = ""
    if data.get("UpdatedAt") is not None:
        import capo_location.types.timestamp

        out["updated_at"] = capo_location.types.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Tags") is not None:
        import capo_location.types.tag_map

        out["tags"] = capo_location.types.tag_map._deserialize_json(data["Tags"])
    return out


def _redact_sensitive(value: GetJobResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "created_at" in value:
        out["created_at"] = "*** Sensitive Data Redacted ***"
    if "ended_at" in value:
        out["ended_at"] = "*** Sensitive Data Redacted ***"
    if "updated_at" in value:
        out["updated_at"] = "*** Sensitive Data Redacted ***"
    return out
