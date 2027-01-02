"""Generated from Smithy shape ``com.amazonaws.eks#AccessEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string
    import capo_eks.types.string_list
    import capo_eks.types.tag_map
    import capo_eks.types.timestamp


class AccessEntry(TypedDict, closed=True):
    cluster_name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of your cluster.</p>"""
    principal_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The ARN of the IAM principal for the access entry. If you ever delete the IAM principal with this ARN, the access entry isn't automatically deleted. We recommend that you delete the access entry with an ARN for an IAM principal that you delete. If you don't delete the access entry and ever recreate the IAM principal, even if it has the same ARN, the access entry won't work. This is because even though the ARN is the same for the recreated IAM principal, the <code>roleID</code> or <code>userID</code> (you can see this with the Security Token Service <code>GetCallerIdentity</code> API) is different for the recreated IAM principal than it was for the original IAM principal. Even though you don't see the IAM principal's <code>roleID</code> or <code>userID</code> for an access entry, Amazon EKS stores it with the access entry.</p>"""
    kubernetes_groups: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>A <code>name</code> that you've specified in a Kubernetes <code>RoleBinding</code> or <code>ClusterRoleBinding</code> object so that Kubernetes authorizes the <code>principalARN</code> access to cluster objects.</p>"""
    access_entry_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The ARN of the access entry.</p>"""
    created_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The Unix epoch timestamp at object creation.</p>"""
    modified_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The Unix epoch timestamp for the last modification to the object.</p>"""
    tags: NotRequired["capo_eks.types.tag_map.TagMap"]
    """<p>Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources.</p>"""
    username: NotRequired["capo_eks.types.string.String"]
    """<p>The <code>name</code> of a user that can authenticate to your cluster.</p>"""
    type: NotRequired["capo_eks.types.string.String"]
    """<p>The type of the access entry.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccessEntry:
    out: AccessEntry = {}  # type: ignore[typeddict-item]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    if data.get("principalArn") is not None:
        out["principal_arn"] = data["principalArn"]
    if data.get("kubernetesGroups") is not None:
        import capo_eks.types.string_list

        out["kubernetes_groups"] = capo_eks.types.string_list._deserialize_json(
            data["kubernetesGroups"]
        )
    if data.get("accessEntryArn") is not None:
        out["access_entry_arn"] = data["accessEntryArn"]
    if data.get("createdAt") is not None:
        import capo_eks.types.timestamp

        out["created_at"] = capo_eks.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("modifiedAt") is not None:
        import capo_eks.types.timestamp

        out["modified_at"] = capo_eks.types.timestamp._deserialize_json(
            data["modifiedAt"]
        )
    if data.get("tags") is not None:
        import capo_eks.types.tag_map

        out["tags"] = capo_eks.types.tag_map._deserialize_json(data["tags"])
    if data.get("username") is not None:
        out["username"] = data["username"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    return out
