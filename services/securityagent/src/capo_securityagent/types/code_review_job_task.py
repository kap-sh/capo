"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeReviewJobTask``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_securityagent.types.category_list
    import capo_securityagent.types.log_location
    import capo_securityagent.types.risk_type
    import capo_securityagent.types.task_execution_status


class CodeReviewJobTask(TypedDict, closed=True):
    task_id: "str"
    """<p>The unique identifier of the task.</p>"""
    code_review_id: NotRequired["str"]
    """<p>The unique identifier of the code review associated with the task.</p>"""
    code_review_job_id: NotRequired["str"]
    """<p>The unique identifier of the code review job that contains the task.</p>"""
    agent_space_id: NotRequired["str"]
    """<p>The unique identifier of the agent space.</p>"""
    title: NotRequired["str"]
    """<p>The title of the task.</p>"""
    description: NotRequired["str"]
    """<p>A description of the task.</p>"""
    categories: NotRequired["capo_securityagent.types.category_list.CategoryList"]
    """<p>The list of categories assigned to the task.</p>"""
    risk_type: NotRequired["capo_securityagent.types.risk_type.RiskType"]
    """<p>The type of security risk the task is testing for.</p>"""
    execution_status: NotRequired[
        "capo_securityagent.types.task_execution_status.TaskExecutionStatus"
    ]
    """<p>The current execution status of the task.</p>"""
    logs_location: NotRequired["capo_securityagent.types.log_location.LogLocation"]
    """<p>The location of the task execution logs.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time the task was created, in UTC format.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time the task was last updated, in UTC format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodeReviewJobTask:
    out: CodeReviewJobTask = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    else:
        out["task_id"] = ""
    if data.get("codeReviewId") is not None:
        out["code_review_id"] = data["codeReviewId"]
    if data.get("codeReviewJobId") is not None:
        out["code_review_job_id"] = data["codeReviewJobId"]
    if data.get("agentSpaceId") is not None:
        out["agent_space_id"] = data["agentSpaceId"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("categories") is not None:
        import capo_securityagent.types.category_list

        out["categories"] = capo_securityagent.types.category_list._deserialize_json(
            data["categories"]
        )
    if data.get("riskType") is not None:
        import capo_securityagent.types.risk_type

        out["risk_type"] = capo_securityagent.types.risk_type._deserialize_json(
            data["riskType"]
        )
    if data.get("executionStatus") is not None:
        import capo_securityagent.types.task_execution_status

        out["execution_status"] = (
            capo_securityagent.types.task_execution_status._deserialize_json(
                data["executionStatus"]
            )
        )
    if data.get("logsLocation") is not None:
        import capo_securityagent.types.log_location

        out["logs_location"] = capo_securityagent.types.log_location._deserialize_json(
            data["logsLocation"]
        )
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    return out
