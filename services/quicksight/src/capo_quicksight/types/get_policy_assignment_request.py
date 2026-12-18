"""Generated from Smithy shape ``com.amazonaws.quicksight#GetPolicyAssignmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.policy_type
    import capo_quicksight.types.principal_arn


class GetPolicyAssignmentRequest(TypedDict, closed=True):
    account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the principal.</p>"""
    policy_type: "capo_quicksight.types.policy_type.PolicyType"
    """<p>The type of policy to describe. Choose one of the following values:</p> <ul> <li> <p> <code>LIMITS_PROFILE</code> – A limits profile that sets resource usage limits.</p> </li> <li> <p> <code>CUSTOM_PERMISSIONS</code> – A custom permissions profile that restricts the capabilities available to a principal.</p> </li> </ul>"""
    principal_arn: "capo_quicksight.types.principal_arn.PrincipalArn"
    """<p>The ARN of the user, group, or account.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPolicyAssignmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPolicyAssignmentRequest:
    out: GetPolicyAssignmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    if data.get("PolicyType") is not None:
        import capo_quicksight.types.policy_type

        out["policy_type"] = capo_quicksight.types.policy_type.deserialize_json(
            data["PolicyType"]
        )
    else:
        import typing

        out["policy_type"] = typing.cast(
            "capo_quicksight.types.policy_type.PolicyType", ""
        )
    if data.get("PrincipalArn") is not None:
        out["principal_arn"] = data["PrincipalArn"]
    else:
        out["principal_arn"] = ""
    return out
