"""Generated from Smithy shape ``com.amazonaws.iotjobsdataplane#DescribeJobExecutionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_jobs_data_plane.types.describe_job_execution_job_id
    import capo_iot_jobs_data_plane.types.execution_number
    import capo_iot_jobs_data_plane.types.include_job_document
    import capo_iot_jobs_data_plane.types.thing_name


class DescribeJobExecutionRequest(TypedDict, closed=True):
    job_id: "capo_iot_jobs_data_plane.types.describe_job_execution_job_id.DescribeJobExecutionJobId"
    """<p>The unique identifier assigned to this job when it was created.</p>"""
    thing_name: "capo_iot_jobs_data_plane.types.thing_name.ThingName"
    """<p>The thing name associated with the device the job execution is running on.</p>"""
    include_job_document: NotRequired[
        "capo_iot_jobs_data_plane.types.include_job_document.IncludeJobDocument"
    ]
    """<p>Optional. Unless set to false, the response contains the job document. The default is true.</p>"""
    execution_number: NotRequired[
        "capo_iot_jobs_data_plane.types.execution_number.ExecutionNumber"
    ]
    """<p>Optional. A number that identifies a particular job execution on a particular device. If not specified, the latest job execution is returned.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeJobExecutionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeJobExecutionRequest:
    out: DescribeJobExecutionRequest = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    else:
        out["job_id"] = ""
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    else:
        out["thing_name"] = ""
    if data.get("includeJobDocument") is not None:
        out["include_job_document"] = data["includeJobDocument"]
    if data.get("executionNumber") is not None:
        out["execution_number"] = data["executionNumber"]
    return out
