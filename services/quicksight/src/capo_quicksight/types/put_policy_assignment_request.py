"""Generated from Smithy shape ``com.amazonaws.quicksight#PutPolicyAssignmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.policy_arn
    import capo_quicksight.types.principal_arn
    import capo_quicksight.types.revision


class PutPolicyAssignmentRequest(TypedDict, closed=True):
    account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the policy and the principal.</p>"""
    policy_arn: "capo_quicksight.types.policy_arn.PolicyArn"
    """<p>The Amazon Resource Name (ARN) of the policy to assign.</p>"""
    principal_arn: "capo_quicksight.types.principal_arn.PrincipalArn"
    """<p>The ARN of the user, group, or account to assign the policy to.</p>"""
    existing_policy_arn: NotRequired["capo_quicksight.types.policy_arn.PolicyArn"]
    """<p>The ARN of the policy that you expect the principal to have before this request. If the principal has a different policy of the same type, or no policy of that type, the request fails with a <code>ConflictException</code> and makes no change. If you don't specify a value, the operation doesn't check the existing assignment.</p>"""
    revision: NotRequired["capo_quicksight.types.revision.Revision"]
    """<p>The revision of the assignment from your most recent read. If the assignment has changed since that revision, the request fails with a <code>ConflictException</code>. If you don't specify a value, the operation doesn't check the revision.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutPolicyAssignmentRequest) -> dict:
    out: dict = {}
    out["PolicyArn"] = value["policy_arn"]
    out["PrincipalArn"] = value["principal_arn"]
    if "existing_policy_arn" in value:
        out["ExistingPolicyArn"] = value["existing_policy_arn"]
    if "revision" in value:
        out["Revision"] = value["revision"]
    return out


def deserialize_json(data: dict) -> PutPolicyAssignmentRequest:
    out: PutPolicyAssignmentRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("ExistingPolicyArn") is not None:
        out["existing_policy_arn"] = data["ExistingPolicyArn"]
    if data.get("Revision") is not None:
        out["revision"] = data["Revision"]
    return out
