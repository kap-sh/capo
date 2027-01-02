"""Generated from Smithy shape ``com.amazonaws.mturk#ReviewReport``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.review_action_detail_list
    import capo_mturk.types.review_result_detail_list


class ReviewReport(TypedDict, closed=True):
    review_results: NotRequired[
        "capo_mturk.types.review_result_detail_list.ReviewResultDetailList"
    ]
    """<p> A list of ReviewResults objects for each action specified in the Review Policy. </p>"""
    review_actions: NotRequired[
        "capo_mturk.types.review_action_detail_list.ReviewActionDetailList"
    ]
    """<p> A list of ReviewAction objects for each action specified in the Review Policy. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReviewReport:
    out: ReviewReport = {}  # type: ignore[typeddict-item]
    if data.get("ReviewResults") is not None:
        import capo_mturk.types.review_result_detail_list

        out["review_results"] = (
            capo_mturk.types.review_result_detail_list._deserialize_aws_json_1_1(
                data["ReviewResults"]
            )
        )
    if data.get("ReviewActions") is not None:
        import capo_mturk.types.review_action_detail_list

        out["review_actions"] = (
            capo_mturk.types.review_action_detail_list._deserialize_aws_json_1_1(
                data["ReviewActions"]
            )
        )
    return out
