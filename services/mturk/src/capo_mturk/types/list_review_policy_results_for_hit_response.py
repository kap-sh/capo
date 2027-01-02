"""Generated from Smithy shape ``com.amazonaws.mturk#ListReviewPolicyResultsForHITResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.entity_id
    import capo_mturk.types.pagination_token
    import capo_mturk.types.review_policy
    import capo_mturk.types.review_report


class ListReviewPolicyResultsForHITResponse(TypedDict, closed=True):
    hit_id: NotRequired["capo_mturk.types.entity_id.EntityId"]
    """<p>The HITId of the HIT for which results have been returned.</p>"""
    assignment_review_policy: NotRequired["capo_mturk.types.review_policy.ReviewPolicy"]
    """<p> The name of the Assignment-level Review Policy. This contains only the PolicyName element. </p>"""
    hit_review_policy: NotRequired["capo_mturk.types.review_policy.ReviewPolicy"]
    """<p>The name of the HIT-level Review Policy. This contains only the PolicyName element.</p>"""
    assignment_review_report: NotRequired["capo_mturk.types.review_report.ReviewReport"]
    """<p> Contains both ReviewResult and ReviewAction elements for an Assignment. </p>"""
    hit_review_report: NotRequired["capo_mturk.types.review_report.ReviewReport"]
    """<p>Contains both ReviewResult and ReviewAction elements for a particular HIT. </p>"""
    next_token: NotRequired["capo_mturk.types.pagination_token.PaginationToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListReviewPolicyResultsForHITResponse:
    out: ListReviewPolicyResultsForHITResponse = {}  # type: ignore[typeddict-item]
    if data.get("HITId") is not None:
        out["hit_id"] = data["HITId"]
    if data.get("AssignmentReviewPolicy") is not None:
        import capo_mturk.types.review_policy

        out["assignment_review_policy"] = (
            capo_mturk.types.review_policy._deserialize_aws_json_1_1(
                data["AssignmentReviewPolicy"]
            )
        )
    if data.get("HITReviewPolicy") is not None:
        import capo_mturk.types.review_policy

        out["hit_review_policy"] = (
            capo_mturk.types.review_policy._deserialize_aws_json_1_1(
                data["HITReviewPolicy"]
            )
        )
    if data.get("AssignmentReviewReport") is not None:
        import capo_mturk.types.review_report

        out["assignment_review_report"] = (
            capo_mturk.types.review_report._deserialize_aws_json_1_1(
                data["AssignmentReviewReport"]
            )
        )
    if data.get("HITReviewReport") is not None:
        import capo_mturk.types.review_report

        out["hit_review_report"] = (
            capo_mturk.types.review_report._deserialize_aws_json_1_1(
                data["HITReviewReport"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
