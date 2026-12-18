"""Generated from Smithy shape ``com.amazonaws.quicksight#ListPrincipalsForPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.list_principals_for_policy_request_max_results_integer
    import capo_quicksight.types.list_principals_for_policy_request_next_token_string
    import capo_quicksight.types.policy_arn
    import capo_quicksight.types.principal_type


class ListPrincipalsForPolicyRequest(TypedDict, closed=True):
    account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the policy.</p>"""
    policy_arn: "capo_quicksight.types.policy_arn.PolicyArn"
    """<p>The ARN of the policy.</p>"""
    principal_type: NotRequired["capo_quicksight.types.principal_type.PrincipalType"]
    """<p>An optional filter that limits the results to principals of the specified type. If you don't specify a value, the operation returns principals of all types. You can specify one of the following values:</p> <ul> <li> <p> <code>USER</code> – An Amazon Quick Sight user.</p> </li> <li> <p> <code>GROUP</code> – An Amazon Quick Sight group.</p> </li> <li> <p> <code>ACCOUNT</code> – The Amazon Quick Sight account.</p> </li> </ul>"""
    max_results: NotRequired[
        "capo_quicksight.types.list_principals_for_policy_request_max_results_integer.ListPrincipalsForPolicyRequestMaxResultsInteger"
    ]
    """<p>The maximum number of results to return in a single call. Valid range is 1–100. If you don't specify a value, the operation returns up to 100 results.</p>"""
    next_token: NotRequired[
        "capo_quicksight.types.list_principals_for_policy_request_next_token_string.ListPrincipalsForPolicyRequestNextTokenString"
    ]
    """<p>The token returned by a previous call. Use it to get the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPrincipalsForPolicyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPrincipalsForPolicyRequest:
    out: ListPrincipalsForPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    if data.get("PolicyArn") is not None:
        out["policy_arn"] = data["PolicyArn"]
    else:
        out["policy_arn"] = ""
    if data.get("PrincipalType") is not None:
        import capo_quicksight.types.principal_type

        out["principal_type"] = capo_quicksight.types.principal_type.deserialize_json(
            data["PrincipalType"]
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
