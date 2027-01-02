"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateIAMPolicyAssignmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.assignment_status
    import capo_quicksight.types.iam_policy_assignment_name
    import capo_quicksight.types.identity_map
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class UpdateIAMPolicyAssignmentResponse(TypedDict, closed=True):
    assignment_name: NotRequired[
        "capo_quicksight.types.iam_policy_assignment_name.IAMPolicyAssignmentName"
    ]
    """<p>The name of the assignment or rule.</p>"""
    assignment_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The ID of the assignment.</p>"""
    policy_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The ARN for the IAM policy applied to the Amazon Quick Sight users and groups specified in this assignment.</p>"""
    identities: NotRequired["capo_quicksight.types.identity_map.IdentityMap"]
    """<p>The Amazon Quick Sight users, groups, or both that the IAM policy is assigned to.</p>"""
    assignment_status: NotRequired[
        "capo_quicksight.types.assignment_status.AssignmentStatus"
    ]
    """<p>The status of the assignment. Possible values are as follows:</p> <ul> <li> <p> <code>ENABLED</code> - Anything specified in this assignment is used when creating the data source.</p> </li> <li> <p> <code>DISABLED</code> - This assignment isn't used when creating the data source.</p> </li> <li> <p> <code>DRAFT</code> - This assignment is an unfinished draft and isn't used when creating the data source.</p> </li> </ul>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateIAMPolicyAssignmentResponse:
    out: UpdateIAMPolicyAssignmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssignmentName") is not None:
        out["assignment_name"] = data["AssignmentName"]
    if data.get("AssignmentId") is not None:
        out["assignment_id"] = data["AssignmentId"]
    if data.get("PolicyArn") is not None:
        out["policy_arn"] = data["PolicyArn"]
    if data.get("Identities") is not None:
        import capo_quicksight.types.identity_map

        out["identities"] = capo_quicksight.types.identity_map._deserialize_json(
            data["Identities"]
        )
    if data.get("AssignmentStatus") is not None:
        import capo_quicksight.types.assignment_status

        out["assignment_status"] = (
            capo_quicksight.types.assignment_status._deserialize_json(
                data["AssignmentStatus"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
