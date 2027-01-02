"""Generated from Smithy shape ``com.amazonaws.organizations#ListPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.next_token
    import capo_organizations.types.policies


class ListPoliciesResponse(TypedDict, closed=True):
    policies: NotRequired["capo_organizations.types.policies.Policies"]
    """<p>A list of policies that match the filter criteria in the request. The output list doesn't include the policy contents. To see the content for a policy, see <a>DescribePolicy</a>.</p>"""
    next_token: NotRequired["capo_organizations.types.next_token.NextToken"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPoliciesResponse:
    out: ListPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Policies") is not None:
        import capo_organizations.types.policies

        out["policies"] = capo_organizations.types.policies._deserialize_aws_json_1_1(
            data["Policies"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
