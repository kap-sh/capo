"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchDeletePolicyAssignmentByPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.batch_delete_policy_assignment_by_policy_request_principal_arns_list
    import capo_quicksight.types.policy_arn


class BatchDeletePolicyAssignmentByPolicyRequest(TypedDict, closed=True):
    account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the policy and the principals.</p>"""
    policy_arn: "capo_quicksight.types.policy_arn.PolicyArn"
    """<p>The ARN of the policy to remove. For each principal, the operation removes the assignment only if the principal currently has this policy.</p>"""
    principal_arns: "capo_quicksight.types.batch_delete_policy_assignment_by_policy_request_principal_arns_list.BatchDeletePolicyAssignmentByPolicyRequestPrincipalArnsList"
    """<p>A list of 1–50 principal ARNs to remove the policy from. Each ARN must be unique within the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDeletePolicyAssignmentByPolicyRequest) -> dict:
    out: dict = {}
    out["PolicyArn"] = value["policy_arn"]
    import capo_quicksight.types.batch_delete_policy_assignment_by_policy_request_principal_arns_list

    out["PrincipalArns"] = (
        capo_quicksight.types.batch_delete_policy_assignment_by_policy_request_principal_arns_list._serialize_json(
            value["principal_arns"]
        )
    )
    return out
