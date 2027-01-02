"""Generated from Smithy shape ``com.amazonaws.mturk#ReviewResultDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mturk.types.review_result_detail

ReviewResultDetailList: TypeAlias = list[
    "capo_mturk.types.review_result_detail.ReviewResultDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReviewResultDetailList:
    import capo_mturk.types.review_result_detail

    out: ReviewResultDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mturk.types.review_result_detail._deserialize_aws_json_1_1(item)
        )
    return out
