"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeReviewJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.code_review_job

CodeReviewJobList: TypeAlias = list[
    "capo_securityagent.types.code_review_job.CodeReviewJob"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodeReviewJobList:
    import capo_securityagent.types.code_review_job

    out: CodeReviewJobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.code_review_job._deserialize_json(item))
    return out
