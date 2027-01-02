"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeReviewSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.code_review_summary

CodeReviewSummaryList: TypeAlias = list[
    "capo_securityagent.types.code_review_summary.CodeReviewSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodeReviewSummaryList:
    import capo_securityagent.types.code_review_summary

    out: CodeReviewSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.code_review_summary._deserialize_json(item))
    return out
