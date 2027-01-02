"""Generated from Smithy shape ``com.amazonaws.eks#AssociateAccessPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.associated_access_policy
    import capo_eks.types.string


class AssociateAccessPolicyResponse(TypedDict, closed=True):
    cluster_name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of your cluster.</p>"""
    principal_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The ARN of the IAM principal for the <code>AccessEntry</code>.</p>"""
    associated_access_policy: NotRequired[
        "capo_eks.types.associated_access_policy.AssociatedAccessPolicy"
    ]
    """<p>The <code>AccessPolicy</code> and scope associated to the <code>AccessEntry</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateAccessPolicyResponse:
    out: AssociateAccessPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    if data.get("principalArn") is not None:
        out["principal_arn"] = data["principalArn"]
    if data.get("associatedAccessPolicy") is not None:
        import capo_eks.types.associated_access_policy

        out["associated_access_policy"] = (
            capo_eks.types.associated_access_policy._deserialize_json(
                data["associatedAccessPolicy"]
            )
        )
    return out
