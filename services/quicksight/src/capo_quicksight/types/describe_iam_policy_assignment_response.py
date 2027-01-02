"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeIAMPolicyAssignmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.iam_policy_assignment
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DescribeIAMPolicyAssignmentResponse(TypedDict, closed=True):
    iam_policy_assignment: NotRequired[
        "capo_quicksight.types.iam_policy_assignment.IAMPolicyAssignment"
    ]
    """<p>Information describing the IAM policy assignment.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeIAMPolicyAssignmentResponse:
    out: DescribeIAMPolicyAssignmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("IAMPolicyAssignment") is not None:
        import capo_quicksight.types.iam_policy_assignment

        out["iam_policy_assignment"] = (
            capo_quicksight.types.iam_policy_assignment._deserialize_json(
                data["IAMPolicyAssignment"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
