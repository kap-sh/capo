"""Generated from Smithy shape ``com.amazonaws.eks#ListAssociatedAccessPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.associated_access_policies_list
    import capo_eks.types.string


class ListAssociatedAccessPoliciesResponse(TypedDict, closed=True):
    cluster_name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of your cluster.</p>"""
    principal_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The ARN of the IAM principal for the <code>AccessEntry</code>.</p>"""
    next_token: NotRequired["capo_eks.types.string.String"]
    """<p>The <code>nextToken</code> value returned from a previous paginated request, where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is null when there are no more results to return.</p> <note> <p>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes.</p> </note>"""
    associated_access_policies: NotRequired[
        "capo_eks.types.associated_access_policies_list.AssociatedAccessPoliciesList"
    ]
    """<p>The list of access policies associated with the access entry.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssociatedAccessPoliciesResponse:
    out: ListAssociatedAccessPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    if data.get("principalArn") is not None:
        out["principal_arn"] = data["principalArn"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("associatedAccessPolicies") is not None:
        import capo_eks.types.associated_access_policies_list

        out["associated_access_policies"] = (
            capo_eks.types.associated_access_policies_list._deserialize_json(
                data["associatedAccessPolicies"]
            )
        )
    return out
