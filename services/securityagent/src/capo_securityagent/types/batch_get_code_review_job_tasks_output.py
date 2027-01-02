"""Generated from Smithy shape ``com.amazonaws.securityagent#BatchGetCodeReviewJobTasksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.code_review_job_task_list
    import capo_securityagent.types.task_id_list


class BatchGetCodeReviewJobTasksOutput(TypedDict, closed=True):
    code_review_job_tasks: NotRequired[
        "capo_securityagent.types.code_review_job_task_list.CodeReviewJobTaskList"
    ]
    """<p>The list of code review job tasks that were found.</p>"""
    not_found: NotRequired["capo_securityagent.types.task_id_list.TaskIdList"]
    """<p>The list of task identifiers that were not found.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetCodeReviewJobTasksOutput:
    out: BatchGetCodeReviewJobTasksOutput = {}  # type: ignore[typeddict-item]
    if data.get("codeReviewJobTasks") is not None:
        import capo_securityagent.types.code_review_job_task_list

        out["code_review_job_tasks"] = (
            capo_securityagent.types.code_review_job_task_list._deserialize_json(
                data["codeReviewJobTasks"]
            )
        )
    if data.get("notFound") is not None:
        import capo_securityagent.types.task_id_list

        out["not_found"] = capo_securityagent.types.task_id_list._deserialize_json(
            data["notFound"]
        )
    return out
