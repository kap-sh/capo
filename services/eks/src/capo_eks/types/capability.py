"""Generated from Smithy shape ``com.amazonaws.eks#Capability``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.capability_configuration_response
    import capo_eks.types.capability_delete_propagation_policy
    import capo_eks.types.capability_health
    import capo_eks.types.capability_status
    import capo_eks.types.capability_type
    import capo_eks.types.string
    import capo_eks.types.tag_map
    import capo_eks.types.timestamp


class Capability(TypedDict, closed=True):
    capability_name: NotRequired["capo_eks.types.string.String"]
    """<p>The unique name of the capability within the cluster.</p>"""
    arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the capability.</p>"""
    cluster_name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of the Amazon EKS cluster that contains this capability.</p>"""
    type: NotRequired["capo_eks.types.capability_type.CapabilityType"]
    """<p>The type of capability. Valid values are <code>ACK</code>, <code>ARGOCD</code>, or <code>KRO</code>.</p>"""
    role_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that the capability uses to interact with Amazon Web Services services.</p>"""
    status: NotRequired["capo_eks.types.capability_status.CapabilityStatus"]
    """<p>The current status of the capability. Valid values include:</p> <ul> <li> <p> <code>CREATING</code> – The capability is being created.</p> </li> <li> <p> <code>ACTIVE</code> – The capability is running and available.</p> </li> <li> <p> <code>UPDATING</code> – The capability is being updated.</p> </li> <li> <p> <code>DELETING</code> – The capability is being deleted.</p> </li> <li> <p> <code>CREATE_FAILED</code> – The capability creation failed.</p> </li> <li> <p> <code>UPDATE_FAILED</code> – The capability update failed.</p> </li> <li> <p> <code>DELETE_FAILED</code> – The capability deletion failed.</p> </li> </ul>"""
    version: NotRequired["capo_eks.types.string.String"]
    """<p>The version of the capability software that is currently running.</p>"""
    configuration: NotRequired[
        "capo_eks.types.capability_configuration_response.CapabilityConfigurationResponse"
    ]
    """<p>The configuration settings for the capability. The structure varies depending on the capability type.</p>"""
    tags: NotRequired["capo_eks.types.tag_map.TagMap"]
    health: NotRequired["capo_eks.types.capability_health.CapabilityHealth"]
    """<p>Health information for the capability, including any issues that may be affecting its operation.</p>"""
    created_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The Unix epoch timestamp in seconds for when the capability was created.</p>"""
    modified_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The Unix epoch timestamp in seconds for when the capability was last modified.</p>"""
    delete_propagation_policy: NotRequired[
        "capo_eks.types.capability_delete_propagation_policy.CapabilityDeletePropagationPolicy"
    ]
    """<p>The delete propagation policy for the capability. Currently, the only supported value is <code>RETAIN</code>, which keeps all resources managed by the capability when the capability is deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Capability:
    out: Capability = {}  # type: ignore[typeddict-item]
    if data.get("capabilityName") is not None:
        out["capability_name"] = data["capabilityName"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    if data.get("type") is not None:
        import capo_eks.types.capability_type

        out["type"] = capo_eks.types.capability_type._deserialize_json(data["type"])
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("status") is not None:
        import capo_eks.types.capability_status

        out["status"] = capo_eks.types.capability_status._deserialize_json(
            data["status"]
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("configuration") is not None:
        import capo_eks.types.capability_configuration_response

        out["configuration"] = (
            capo_eks.types.capability_configuration_response._deserialize_json(
                data["configuration"]
            )
        )
    if data.get("tags") is not None:
        import capo_eks.types.tag_map

        out["tags"] = capo_eks.types.tag_map._deserialize_json(data["tags"])
    if data.get("health") is not None:
        import capo_eks.types.capability_health

        out["health"] = capo_eks.types.capability_health._deserialize_json(
            data["health"]
        )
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
    if data.get("deletePropagationPolicy") is not None:
        import capo_eks.types.capability_delete_propagation_policy

        out["delete_propagation_policy"] = (
            capo_eks.types.capability_delete_propagation_policy._deserialize_json(
                data["deletePropagationPolicy"]
            )
        )
    return out
