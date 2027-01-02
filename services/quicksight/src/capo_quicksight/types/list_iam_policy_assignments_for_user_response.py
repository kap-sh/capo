"""Generated from Smithy shape ``com.amazonaws.quicksight#ListIAMPolicyAssignmentsForUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.active_iam_policy_assignment_list
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListIAMPolicyAssignmentsForUserResponse(TypedDict, closed=True):
    active_assignments: NotRequired[
        "capo_quicksight.types.active_iam_policy_assignment_list.ActiveIAMPolicyAssignmentList"
    ]
    """<p>The active assignments for this user.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIAMPolicyAssignmentsForUserResponse:
    out: ListIAMPolicyAssignmentsForUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("ActiveAssignments") is not None:
        import capo_quicksight.types.active_iam_policy_assignment_list

        out["active_assignments"] = (
            capo_quicksight.types.active_iam_policy_assignment_list._deserialize_json(
                data["ActiveAssignments"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
