"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeIAMPolicyAssignmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.iam_policy_assignment_name
    import capo_quicksight.types.namespace


class DescribeIAMPolicyAssignmentRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the assignment that you want to describe.</p>"""
    assignment_name: (
        "capo_quicksight.types.iam_policy_assignment_name.IAMPolicyAssignmentName"
    )
    """<p>The name of the assignment, also called a rule.</p>"""
    namespace: "capo_quicksight.types.namespace.Namespace"
    """<p>The namespace that contains the assignment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeIAMPolicyAssignmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeIAMPolicyAssignmentRequest:
    out: DescribeIAMPolicyAssignmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("AssignmentName") is not None:
        out["assignment_name"] = data["AssignmentName"]
    else:
        out["assignment_name"] = ""
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    else:
        out["namespace"] = ""
    return out
