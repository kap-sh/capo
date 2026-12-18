"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchPutPolicyAssignmentByPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.batch_put_policy_assignment_by_policy_request_assignments_list
    import capo_quicksight.types.policy_arn


class BatchPutPolicyAssignmentByPolicyRequest(TypedDict, closed=True):
    account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the policy and the principals.</p>"""
    policy_arn: "capo_quicksight.types.policy_arn.PolicyArn"
    """<p>The ARN of the policy to assign.</p>"""
    assignments: "capo_quicksight.types.batch_put_policy_assignment_by_policy_request_assignments_list.BatchPutPolicyAssignmentByPolicyRequestAssignmentsList"
    """<p>A list of 1–50 principals to assign the policy to. Each principal ARN must be unique within the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchPutPolicyAssignmentByPolicyRequest) -> dict:
    out: dict = {}
    out["PolicyArn"] = value["policy_arn"]
    import capo_quicksight.types.batch_put_policy_assignment_by_policy_request_assignments_list

    out["Assignments"] = (
        capo_quicksight.types.batch_put_policy_assignment_by_policy_request_assignments_list.serialize_json(
            value["assignments"]
        )
    )
    return out


def deserialize_json(data: dict) -> BatchPutPolicyAssignmentByPolicyRequest:
    out: BatchPutPolicyAssignmentByPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    if data.get("PolicyArn") is not None:
        out["policy_arn"] = data["PolicyArn"]
    else:
        out["policy_arn"] = ""
    if data.get("Assignments") is not None:
        import capo_quicksight.types.batch_put_policy_assignment_by_policy_request_assignments_list

        out["assignments"] = (
            capo_quicksight.types.batch_put_policy_assignment_by_policy_request_assignments_list.deserialize_json(
                data["Assignments"]
            )
        )
    else:
        out["assignments"] = []
    return out
