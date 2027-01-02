"""Generated from Smithy shape ``com.amazonaws.devicefarm#JobReportMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.double
    import capo_device_farm.types.integer


class JobReportMetrics(TypedDict, closed=True):
    jobs_total: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The total number of jobs in the run.</p>"""
    jobs_passed: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of jobs that passed.</p>"""
    jobs_failed: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of jobs that failed.</p>"""
    jobs_skipped: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of jobs that were skipped.</p>"""
    jobs_errored: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of jobs that errored.</p>"""
    jobs_stopped: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of jobs that were stopped.</p>"""
    jobs_passed_percentage: NotRequired["capo_device_farm.types.double.Double"]
    """<p>The percentage of jobs that passed.</p>"""
    total_job_execution_duration_seconds: NotRequired[
        "capo_device_farm.types.double.Double"
    ]
    """<p>The total execution duration of all jobs in the run, in seconds.</p>"""
    average_job_execution_duration_seconds: NotRequired[
        "capo_device_farm.types.double.Double"
    ]
    """<p>The average execution duration of jobs in the run, in seconds.</p>"""
    median_job_execution_duration_seconds: NotRequired[
        "capo_device_farm.types.double.Double"
    ]
    """<p>The median execution duration of jobs in the run, in seconds.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> JobReportMetrics:
    out: JobReportMetrics = {}  # type: ignore[typeddict-item]
    if data.get("jobsTotal") is not None:
        out["jobs_total"] = data["jobsTotal"]
    if data.get("jobsPassed") is not None:
        out["jobs_passed"] = data["jobsPassed"]
    if data.get("jobsFailed") is not None:
        out["jobs_failed"] = data["jobsFailed"]
    if data.get("jobsSkipped") is not None:
        out["jobs_skipped"] = data["jobsSkipped"]
    if data.get("jobsErrored") is not None:
        out["jobs_errored"] = data["jobsErrored"]
    if data.get("jobsStopped") is not None:
        out["jobs_stopped"] = data["jobsStopped"]
    if data.get("jobsPassedPercentage") is not None:
        out["jobs_passed_percentage"] = float(data["jobsPassedPercentage"])
    if data.get("totalJobExecutionDurationSeconds") is not None:
        out["total_job_execution_duration_seconds"] = float(
            data["totalJobExecutionDurationSeconds"]
        )
    if data.get("averageJobExecutionDurationSeconds") is not None:
        out["average_job_execution_duration_seconds"] = float(
            data["averageJobExecutionDurationSeconds"]
        )
    if data.get("medianJobExecutionDurationSeconds") is not None:
        out["median_job_execution_duration_seconds"] = float(
            data["medianJobExecutionDurationSeconds"]
        )
    return out
