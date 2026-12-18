"""Generated from Smithy shape ``com.amazonaws.eks#UpdateCapabilityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.capability_delete_propagation_policy
    import capo_eks.types.string
    import capo_eks.types.update_capability_configuration


class UpdateCapabilityRequest(TypedDict, closed=True):
    cluster_name: "capo_eks.types.string.String"
    """<p>The name of the Amazon EKS cluster that contains the capability you want to update configuration for.</p>"""
    capability_name: "capo_eks.types.string.String"
    """<p>The name of the capability to update configuration for.</p>"""
    role_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that the capability uses to interact with Amazon Web Services services. If you specify a new role ARN, the capability will start using the new role for all subsequent operations.</p>"""
    configuration: NotRequired[
        "capo_eks.types.update_capability_configuration.UpdateCapabilityConfiguration"
    ]
    """<p>The updated configuration settings for the capability. You only need to specify the configuration parameters you want to change. For Argo CD capabilities, you can update RBAC role mappings and network access settings.</p>"""
    client_request_token: NotRequired["capo_eks.types.string.String"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This token is valid for 24 hours after creation.</p>"""
    delete_propagation_policy: NotRequired[
        "capo_eks.types.capability_delete_propagation_policy.CapabilityDeletePropagationPolicy"
    ]
    """<p>The updated delete propagation policy for the capability. Currently, the only supported value is <code>RETAIN</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateCapabilityRequest) -> dict:
    out: dict = {}
    if "role_arn" in value:
        out["roleArn"] = value["role_arn"]
    if "configuration" in value:
        import capo_eks.types.update_capability_configuration

        out["configuration"] = (
            capo_eks.types.update_capability_configuration.serialize_json(
                value["configuration"]
            )
        )
    if "client_request_token" in value:
        out["clientRequestToken"] = value["client_request_token"]
    if "delete_propagation_policy" in value:
        import capo_eks.types.capability_delete_propagation_policy

        out["deletePropagationPolicy"] = (
            capo_eks.types.capability_delete_propagation_policy.serialize_json(
                value["delete_propagation_policy"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateCapabilityRequest:
    out: UpdateCapabilityRequest = {}  # type: ignore[typeddict-item]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    else:
        out["cluster_name"] = ""
    if data.get("capabilityName") is not None:
        out["capability_name"] = data["capabilityName"]
    else:
        out["capability_name"] = ""
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("configuration") is not None:
        import capo_eks.types.update_capability_configuration

        out["configuration"] = (
            capo_eks.types.update_capability_configuration.deserialize_json(
                data["configuration"]
            )
        )
    if data.get("clientRequestToken") is not None:
        out["client_request_token"] = data["clientRequestToken"]
    if data.get("deletePropagationPolicy") is not None:
        import capo_eks.types.capability_delete_propagation_policy

        out["delete_propagation_policy"] = (
            capo_eks.types.capability_delete_propagation_policy.deserialize_json(
                data["deletePropagationPolicy"]
            )
        )
    return out
