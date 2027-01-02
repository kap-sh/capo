"""Generated from Smithy shape ``com.amazonaws.eks#Addon``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.addon_health
    import capo_eks.types.addon_namespace_config_response
    import capo_eks.types.addon_status
    import capo_eks.types.cluster_name
    import capo_eks.types.marketplace_information
    import capo_eks.types.string
    import capo_eks.types.string_list
    import capo_eks.types.tag_map
    import capo_eks.types.timestamp


class Addon(TypedDict, closed=True):
    addon_name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of the add-on.</p>"""
    cluster_name: NotRequired["capo_eks.types.cluster_name.ClusterName"]
    """<p>The name of your cluster.</p>"""
    status: NotRequired["capo_eks.types.addon_status.AddonStatus"]
    """<p>The status of the add-on.</p>"""
    addon_version: NotRequired["capo_eks.types.string.String"]
    """<p>The version of the add-on.</p>"""
    health: NotRequired["capo_eks.types.addon_health.AddonHealth"]
    """<p>An object that represents the health of the add-on.</p>"""
    addon_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the add-on.</p>"""
    created_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The Unix epoch timestamp at object creation.</p>"""
    modified_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The Unix epoch timestamp for the last modification to the object.</p>"""
    service_account_role_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that's bound to the Kubernetes <code>ServiceAccount</code> object that the add-on uses.</p>"""
    tags: NotRequired["capo_eks.types.tag_map.TagMap"]
    """<p>Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources.</p>"""
    publisher: NotRequired["capo_eks.types.string.String"]
    """<p>The publisher of the add-on.</p>"""
    owner: NotRequired["capo_eks.types.string.String"]
    """<p>The owner of the add-on.</p>"""
    marketplace_information: NotRequired[
        "capo_eks.types.marketplace_information.MarketplaceInformation"
    ]
    """<p>Information about an Amazon EKS add-on from the Amazon Web Services Marketplace.</p>"""
    configuration_values: NotRequired["capo_eks.types.string.String"]
    """<p>The configuration values that you provided.</p>"""
    pod_identity_associations: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>An array of EKS Pod Identity associations owned by the add-on. Each association maps a role to a service account in a namespace in the cluster.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/eks/latest/userguide/add-ons-iam.html">Attach an IAM Role to an Amazon EKS add-on using EKS Pod Identity</a> in the <i>Amazon EKS User Guide</i>.</p>"""
    namespace_config: NotRequired[
        "capo_eks.types.addon_namespace_config_response.AddonNamespaceConfigResponse"
    ]
    """<p>The namespace configuration for the addon. This specifies the Kubernetes namespace where the addon is installed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Addon:
    out: Addon = {}  # type: ignore[typeddict-item]
    if data.get("addonName") is not None:
        out["addon_name"] = data["addonName"]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    if data.get("status") is not None:
        import capo_eks.types.addon_status

        out["status"] = capo_eks.types.addon_status._deserialize_json(data["status"])
    if data.get("addonVersion") is not None:
        out["addon_version"] = data["addonVersion"]
    if data.get("health") is not None:
        import capo_eks.types.addon_health

        out["health"] = capo_eks.types.addon_health._deserialize_json(data["health"])
    if data.get("addonArn") is not None:
        out["addon_arn"] = data["addonArn"]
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
    if data.get("serviceAccountRoleArn") is not None:
        out["service_account_role_arn"] = data["serviceAccountRoleArn"]
    if data.get("tags") is not None:
        import capo_eks.types.tag_map

        out["tags"] = capo_eks.types.tag_map._deserialize_json(data["tags"])
    if data.get("publisher") is not None:
        out["publisher"] = data["publisher"]
    if data.get("owner") is not None:
        out["owner"] = data["owner"]
    if data.get("marketplaceInformation") is not None:
        import capo_eks.types.marketplace_information

        out["marketplace_information"] = (
            capo_eks.types.marketplace_information._deserialize_json(
                data["marketplaceInformation"]
            )
        )
    if data.get("configurationValues") is not None:
        out["configuration_values"] = data["configurationValues"]
    if data.get("podIdentityAssociations") is not None:
        import capo_eks.types.string_list

        out["pod_identity_associations"] = capo_eks.types.string_list._deserialize_json(
            data["podIdentityAssociations"]
        )
    if data.get("namespaceConfig") is not None:
        import capo_eks.types.addon_namespace_config_response

        out["namespace_config"] = (
            capo_eks.types.addon_namespace_config_response._deserialize_json(
                data["namespaceConfig"]
            )
        )
    return out
