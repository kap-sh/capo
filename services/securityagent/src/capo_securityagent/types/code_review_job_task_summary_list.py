"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeReviewJobTaskSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.code_review_job_task_summary

CodeReviewJobTaskSummaryList: TypeAlias = list[
    "capo_securityagent.types.code_review_job_task_summary.CodeReviewJobTaskSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodeReviewJobTaskSummaryList:
    import capo_securityagent.types.code_review_job_task_summary

    out: CodeReviewJobTaskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.code_review_job_task_summary._deserialize_json(
                item
            )
        )
    return out
