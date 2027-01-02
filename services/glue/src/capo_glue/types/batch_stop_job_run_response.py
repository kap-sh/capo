"""Generated from Smithy shape ``com.amazonaws.glue#BatchStopJobRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.batch_stop_job_run_error_list
    import capo_glue.types.batch_stop_job_run_successful_submission_list


class BatchStopJobRunResponse(TypedDict, closed=True):
    successful_submissions: NotRequired[
        "capo_glue.types.batch_stop_job_run_successful_submission_list.BatchStopJobRunSuccessfulSubmissionList"
    ]
    """<p>A list of the JobRuns that were successfully submitted for stopping.</p>"""
    errors: NotRequired[
        "capo_glue.types.batch_stop_job_run_error_list.BatchStopJobRunErrorList"
    ]
    """<p>A list of the errors that were encountered in trying to stop <code>JobRuns</code>, including the <code>JobRunId</code> for which each error was encountered and details about the error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchStopJobRunResponse:
    out: BatchStopJobRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("SuccessfulSubmissions") is not None:
        import capo_glue.types.batch_stop_job_run_successful_submission_list

        out["successful_submissions"] = (
            capo_glue.types.batch_stop_job_run_successful_submission_list._deserialize_aws_json_1_1(
                data["SuccessfulSubmissions"]
            )
        )
    if data.get("Errors") is not None:
        import capo_glue.types.batch_stop_job_run_error_list

        out["errors"] = (
            capo_glue.types.batch_stop_job_run_error_list._deserialize_aws_json_1_1(
                data["Errors"]
            )
        )
    return out
