"""Generated from Smithy shape ``com.amazonaws.quicksight#ListIAMPolicyAssignmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.iam_policy_assignment_summary_list
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListIAMPolicyAssignmentsResponse(TypedDict, closed=True):
    iam_policy_assignments: NotRequired[
        "capo_quicksight.types.iam_policy_assignment_summary_list.IAMPolicyAssignmentSummaryList"
    ]
    """<p>Information describing the IAM policy assignments.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIAMPolicyAssignmentsResponse:
    out: ListIAMPolicyAssignmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("IAMPolicyAssignments") is not None:
        import capo_quicksight.types.iam_policy_assignment_summary_list

        out["iam_policy_assignments"] = (
            capo_quicksight.types.iam_policy_assignment_summary_list._deserialize_json(
                data["IAMPolicyAssignments"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
