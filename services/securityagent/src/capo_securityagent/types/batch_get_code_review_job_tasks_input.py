"""Generated from Smithy shape ``com.amazonaws.securityagent#BatchGetCodeReviewJobTasksInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.task_id_list


class BatchGetCodeReviewJobTasksInput(TypedDict, closed=True):
    agent_space_id: "str"
    """<p>The unique identifier of the agent space that contains the tasks.</p>"""
    code_review_job_task_ids: "capo_securityagent.types.task_id_list.TaskIdList"
    """<p>The list of task identifiers to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetCodeReviewJobTasksInput) -> dict:
    out: dict = {}
    out["agentSpaceId"] = value["agent_space_id"]
    import capo_securityagent.types.task_id_list

    out["codeReviewJobTaskIds"] = capo_securityagent.types.task_id_list._serialize_json(
        value["code_review_job_task_ids"]
    )
    return out
