"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeReviewJobTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.code_review_job_task

CodeReviewJobTaskList: TypeAlias = list[
    "capo_securityagent.types.code_review_job_task.CodeReviewJobTask"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodeReviewJobTaskList:
    import capo_securityagent.types.code_review_job_task

    out: CodeReviewJobTaskList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.code_review_job_task._deserialize_json(item)
        )
    return out
