"""Generated from Smithy shape ``com.amazonaws.eks#AssociatedAccessPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.access_scope
    import capo_eks.types.string
    import capo_eks.types.timestamp


class AssociatedAccessPolicy(TypedDict, closed=True):
    policy_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The ARN of the <code>AccessPolicy</code>.</p>"""
    access_scope: NotRequired["capo_eks.types.access_scope.AccessScope"]
    """<p>The scope of the access policy.</p>"""
    associated_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The date and time the <code>AccessPolicy</code> was associated with an <code>AccessEntry</code>.</p>"""
    modified_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The Unix epoch timestamp for the last modification to the object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociatedAccessPolicy:
    out: AssociatedAccessPolicy = {}  # type: ignore[typeddict-item]
    if data.get("policyArn") is not None:
        out["policy_arn"] = data["policyArn"]
    if data.get("accessScope") is not None:
        import capo_eks.types.access_scope

        out["access_scope"] = capo_eks.types.access_scope._deserialize_json(
            data["accessScope"]
        )
    if data.get("associatedAt") is not None:
        import capo_eks.types.timestamp

        out["associated_at"] = capo_eks.types.timestamp._deserialize_json(
            data["associatedAt"]
        )
    if data.get("modifiedAt") is not None:
        import capo_eks.types.timestamp

        out["modified_at"] = capo_eks.types.timestamp._deserialize_json(
            data["modifiedAt"]
        )
    return out
