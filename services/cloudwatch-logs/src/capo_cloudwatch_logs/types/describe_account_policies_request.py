"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeAccountPoliciesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.account_ids
    import capo_cloudwatch_logs.types.next_token
    import capo_cloudwatch_logs.types.policy_name
    import capo_cloudwatch_logs.types.policy_type


class DescribeAccountPoliciesRequest(TypedDict, closed=True):
    policy_type: "capo_cloudwatch_logs.types.policy_type.PolicyType"
    """<p>Use this parameter to limit the returned policies to only the policies that match the policy type that you specify.</p>"""
    policy_name: NotRequired["capo_cloudwatch_logs.types.policy_name.PolicyName"]
    """<p>Use this parameter to limit the returned policies to only the policy with the name that you specify.</p>"""
    account_identifiers: NotRequired[
        "capo_cloudwatch_logs.types.account_ids.AccountIds"
    ]
    """<p>If you are using an account that is set up as a monitoring account for CloudWatch unified cross-account observability, you can use this to specify the account ID of a source account. If you do, the operation returns the account policy for the specified account. Currently, you can specify only one account ID in this parameter.</p> <p>If you omit this parameter, only the policy in the current account is returned.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeAccountPoliciesRequest) -> dict:
    out: dict = {}
    import capo_cloudwatch_logs.types.policy_type

    out["policyType"] = capo_cloudwatch_logs.types.policy_type._serialize_aws_json_1_1(
        value["policy_type"]
    )
    if "policy_name" in value:
        out["policyName"] = value["policy_name"]
    if "account_identifiers" in value:
        import capo_cloudwatch_logs.types.account_ids

        out["accountIdentifiers"] = (
            capo_cloudwatch_logs.types.account_ids._serialize_aws_json_1_1(
                value["account_identifiers"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
