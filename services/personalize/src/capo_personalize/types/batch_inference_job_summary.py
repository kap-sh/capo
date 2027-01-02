"""Generated from Smithy shape ``com.amazonaws.personalize#BatchInferenceJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.batch_inference_job_mode
    import capo_personalize.types.date
    import capo_personalize.types.failure_reason
    import capo_personalize.types.name
    import capo_personalize.types.status


class BatchInferenceJobSummary(TypedDict, closed=True):
    batch_inference_job_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the batch inference job.</p>"""
    job_name: NotRequired["capo_personalize.types.name.Name"]
    """<p>The name of the batch inference job.</p>"""
    status: NotRequired["capo_personalize.types.status.Status"]
    """<p>The status of the batch inference job. The status is one of the following values:</p> <ul> <li> <p>PENDING</p> </li> <li> <p>IN PROGRESS</p> </li> <li> <p>ACTIVE</p> </li> <li> <p>CREATE FAILED</p> </li> </ul>"""
    creation_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The time at which the batch inference job was created.</p>"""
    last_updated_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The time at which the batch inference job was last updated.</p>"""
    failure_reason: NotRequired["capo_personalize.types.failure_reason.FailureReason"]
    """<p>If the batch inference job failed, the reason for the failure.</p>"""
    solution_version_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The ARN of the solution version used by the batch inference job.</p>"""
    batch_inference_job_mode: NotRequired[
        "capo_personalize.types.batch_inference_job_mode.BatchInferenceJobMode"
    ]
    """<p>The job's mode.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchInferenceJobSummary:
    out: BatchInferenceJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("batchInferenceJobArn") is not None:
        out["batch_inference_job_arn"] = data["batchInferenceJobArn"]
    if data.get("jobName") is not None:
        out["job_name"] = data["jobName"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("creationDateTime") is not None:
        import capo_personalize.types.date

        out["creation_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_personalize.types.date

        out["last_updated_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["lastUpdatedDateTime"]
            )
        )
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    if data.get("solutionVersionArn") is not None:
        out["solution_version_arn"] = data["solutionVersionArn"]
    if data.get("batchInferenceJobMode") is not None:
        import capo_personalize.types.batch_inference_job_mode

        out["batch_inference_job_mode"] = (
            capo_personalize.types.batch_inference_job_mode._deserialize_aws_json_1_1(
                data["batchInferenceJobMode"]
            )
        )
    return out
