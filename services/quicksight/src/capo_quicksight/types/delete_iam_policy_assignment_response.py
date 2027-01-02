"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteIAMPolicyAssignmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.iam_policy_assignment_name
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DeleteIAMPolicyAssignmentResponse(TypedDict, closed=True):
    assignment_name: NotRequired[
        "capo_quicksight.types.iam_policy_assignment_name.IAMPolicyAssignmentName"
    ]
    """<p>The name of the assignment. </p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteIAMPolicyAssignmentResponse:
    out: DeleteIAMPolicyAssignmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssignmentName") is not None:
        out["assignment_name"] = data["AssignmentName"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
