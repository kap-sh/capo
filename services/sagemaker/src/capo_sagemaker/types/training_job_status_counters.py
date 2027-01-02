"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingJobStatusCounters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.training_job_status_counter


class TrainingJobStatusCounters(TypedDict, closed=True):
    completed: NotRequired[
        "capo_sagemaker.types.training_job_status_counter.TrainingJobStatusCounter"
    ]
    """<p>The number of completed training jobs launched by the hyperparameter tuning job.</p>"""
    in_progress: NotRequired[
        "capo_sagemaker.types.training_job_status_counter.TrainingJobStatusCounter"
    ]
    """<p>The number of in-progress training jobs launched by a hyperparameter tuning job.</p>"""
    retryable_error: NotRequired[
        "capo_sagemaker.types.training_job_status_counter.TrainingJobStatusCounter"
    ]
    """<p>The number of training jobs that failed, but can be retried. A failed training job can be retried only if it failed because an internal service error occurred.</p>"""
    non_retryable_error: NotRequired[
        "capo_sagemaker.types.training_job_status_counter.TrainingJobStatusCounter"
    ]
    """<p>The number of training jobs that failed and can't be retried. A failed training job can't be retried if it failed because a client error occurred.</p>"""
    stopped: NotRequired[
        "capo_sagemaker.types.training_job_status_counter.TrainingJobStatusCounter"
    ]
    """<p>The number of training jobs launched by a hyperparameter tuning job that were manually stopped.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrainingJobStatusCounters:
    out: TrainingJobStatusCounters = {}  # type: ignore[typeddict-item]
    if data.get("Completed") is not None:
        out["completed"] = data["Completed"]
    if data.get("InProgress") is not None:
        out["in_progress"] = data["InProgress"]
    if data.get("RetryableError") is not None:
        out["retryable_error"] = data["RetryableError"]
    if data.get("NonRetryableError") is not None:
        out["non_retryable_error"] = data["NonRetryableError"]
    if data.get("Stopped") is not None:
        out["stopped"] = data["Stopped"]
    return out
