"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeReviewJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.code_review_job_summary

CodeReviewJobSummaryList: TypeAlias = list[
    "capo_securityagent.types.code_review_job_summary.CodeReviewJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodeReviewJobSummaryList:
    import capo_securityagent.types.code_review_job_summary

    out: CodeReviewJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.code_review_job_summary._deserialize_json(item)
        )
    return out
