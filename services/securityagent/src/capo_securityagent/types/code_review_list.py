"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeReviewList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.code_review

CodeReviewList: TypeAlias = list["capo_securityagent.types.code_review.CodeReview"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodeReviewList:
    import capo_securityagent.types.code_review

    out: CodeReviewList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.code_review._deserialize_json(item))
    return out


def _redact_sensitive(value: CodeReviewList) -> list[Any]:
    import capo_securityagent.types.code_review

    return [
        capo_securityagent.types.code_review._redact_sensitive(item) for item in value
    ]
