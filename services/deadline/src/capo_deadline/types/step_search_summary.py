"""Generated from Smithy shape ``com.amazonaws.deadline#StepSearchSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.created_at
    import capo_deadline.types.created_by
    import capo_deadline.types.ended_at
    import capo_deadline.types.job_id
    import capo_deadline.types.parameter_space
    import capo_deadline.types.queue_id
    import capo_deadline.types.started_at
    import capo_deadline.types.step_id
    import capo_deadline.types.step_lifecycle_status
    import capo_deadline.types.step_name
    import capo_deadline.types.step_target_task_run_status
    import capo_deadline.types.string
    import capo_deadline.types.task_failure_retry_count
    import capo_deadline.types.task_run_status
    import capo_deadline.types.task_run_status_counts
    import capo_deadline.types.updated_at
    import capo_deadline.types.updated_by


class StepSearchSummary(TypedDict, closed=True):
    step_id: NotRequired["capo_deadline.types.step_id.StepId"]
    """The step ID."""
    job_id: NotRequired["capo_deadline.types.job_id.JobId"]
    """The job ID."""
    queue_id: NotRequired["capo_deadline.types.queue_id.QueueId"]
    """The queue ID."""
    name: NotRequired["capo_deadline.types.step_name.StepName"]
    """The step name."""
    lifecycle_status: NotRequired[
        "capo_deadline.types.step_lifecycle_status.StepLifecycleStatus"
    ]
    """The life cycle status."""
    lifecycle_status_message: NotRequired["capo_deadline.types.string.String"]
    """The life cycle status message."""
    task_run_status: NotRequired["capo_deadline.types.task_run_status.TaskRunStatus"]
    """<p>The task run status for the job.</p> <ul> <li> <p> <code>PENDING</code> - pending and waiting for resources.</p> </li> <li> <p> <code>READY</code> - ready to be processed.</p> </li> <li> <p> <code>ASSIGNED</code> - assigned and will run next on a worker.</p> </li> <li> <p> <code>SCHEDULED</code> - scheduled to be run on a worker.</p> </li> <li> <p> <code>INTERRUPTING</code> - being interrupted.</p> </li> <li> <p> <code>RUNNING</code> - running on a worker.</p> </li> <li> <p> <code>SUSPENDED</code> - the task is suspended.</p> </li> <li> <p> <code>CANCELED</code> - the task has been canceled.</p> </li> <li> <p> <code>FAILED</code> - the task has failed.</p> </li> <li> <p> <code>SUCCEEDED</code> - the task has succeeded.</p> </li> </ul>"""
    target_task_run_status: NotRequired[
        "capo_deadline.types.step_target_task_run_status.StepTargetTaskRunStatus"
    ]
    """The task status to update the job's tasks to."""
    task_run_status_counts: NotRequired[
        "capo_deadline.types.task_run_status_counts.TaskRunStatusCounts"
    ]
    """The number of tasks running on the job."""
    task_failure_retry_count: NotRequired[
        "capo_deadline.types.task_failure_retry_count.TaskFailureRetryCount"
    ]
    """The total number of times tasks from the step failed and were retried."""
    created_at: NotRequired["capo_deadline.types.created_at.CreatedAt"]
    """The date and time the resource was created."""
    created_by: NotRequired["capo_deadline.types.created_by.CreatedBy"]
    """The user or system that created this resource."""
    started_at: NotRequired["capo_deadline.types.started_at.StartedAt"]
    """The date and time the resource started running."""
    ended_at: NotRequired["capo_deadline.types.ended_at.EndedAt"]
    """The date and time the resource ended running."""
    updated_at: NotRequired["capo_deadline.types.updated_at.UpdatedAt"]
    """The date and time the resource was updated."""
    updated_by: NotRequired["capo_deadline.types.updated_by.UpdatedBy"]
    """The user or system that updated this resource."""
    parameter_space: NotRequired["capo_deadline.types.parameter_space.ParameterSpace"]
    """The parameters and combination expressions for the search."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StepSearchSummary:
    out: StepSearchSummary = {}  # type: ignore[typeddict-item]
    if data.get("stepId") is not None:
        out["step_id"] = data["stepId"]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    if data.get("queueId") is not None:
        out["queue_id"] = data["queueId"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("lifecycleStatus") is not None:
        import capo_deadline.types.step_lifecycle_status

        out["lifecycle_status"] = (
            capo_deadline.types.step_lifecycle_status._deserialize_json(
                data["lifecycleStatus"]
            )
        )
    if data.get("lifecycleStatusMessage") is not None:
        out["lifecycle_status_message"] = data["lifecycleStatusMessage"]
    if data.get("taskRunStatus") is not None:
        import capo_deadline.types.task_run_status

        out["task_run_status"] = capo_deadline.types.task_run_status._deserialize_json(
            data["taskRunStatus"]
        )
    if data.get("targetTaskRunStatus") is not None:
        import capo_deadline.types.step_target_task_run_status

        out["target_task_run_status"] = (
            capo_deadline.types.step_target_task_run_status._deserialize_json(
                data["targetTaskRunStatus"]
            )
        )
    if data.get("taskRunStatusCounts") is not None:
        import capo_deadline.types.task_run_status_counts

        out["task_run_status_counts"] = (
            capo_deadline.types.task_run_status_counts._deserialize_json(
                data["taskRunStatusCounts"]
            )
        )
    if data.get("taskFailureRetryCount") is not None:
        out["task_failure_retry_count"] = data["taskFailureRetryCount"]
    if data.get("createdAt") is not None:
        import capo_deadline.types.created_at

        out["created_at"] = capo_deadline.types.created_at._deserialize_json(
            data["createdAt"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("startedAt") is not None:
        import capo_deadline.types.started_at

        out["started_at"] = capo_deadline.types.started_at._deserialize_json(
            data["startedAt"]
        )
    if data.get("endedAt") is not None:
        import capo_deadline.types.ended_at

        out["ended_at"] = capo_deadline.types.ended_at._deserialize_json(
            data["endedAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_deadline.types.updated_at

        out["updated_at"] = capo_deadline.types.updated_at._deserialize_json(
            data["updatedAt"]
        )
    if data.get("updatedBy") is not None:
        out["updated_by"] = data["updatedBy"]
    if data.get("parameterSpace") is not None:
        import capo_deadline.types.parameter_space

        out["parameter_space"] = capo_deadline.types.parameter_space._deserialize_json(
            data["parameterSpace"]
        )
    return out
