"""Generated from Smithy shape ``com.amazonaws.quicksight#DeletePolicyAssignmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.policy_arn
    import capo_quicksight.types.principal_arn
    import capo_quicksight.types.revision


class DeletePolicyAssignmentRequest(TypedDict, closed=True):
    account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the principal.</p>"""
    policy_arn: "capo_quicksight.types.policy_arn.PolicyArn"
    """<p>The ARN of the policy to remove. The operation removes the assignment only if the principal currently has this policy.</p>"""
    principal_arn: "capo_quicksight.types.principal_arn.PrincipalArn"
    """<p>The ARN of the user, group, or account to remove the policy from.</p>"""
    revision: NotRequired["capo_quicksight.types.revision.Revision"]
    """<p>The revision of the assignment from your most recent read. If the assignment has changed since that revision, the request fails with a <code>ConflictException</code>. If you don't specify a value, the operation doesn't check the revision.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeletePolicyAssignmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeletePolicyAssignmentRequest:
    out: DeletePolicyAssignmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    if data.get("PolicyArn") is not None:
        out["policy_arn"] = data["PolicyArn"]
    else:
        out["policy_arn"] = ""
    if data.get("PrincipalArn") is not None:
        out["principal_arn"] = data["PrincipalArn"]
    else:
        out["principal_arn"] = ""
    if data.get("Revision") is not None:
        out["revision"] = data["Revision"]
    return out
