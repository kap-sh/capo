"""Generated from Smithy shape ``com.amazonaws.eks#WorkloadIdentityConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.boxed_boolean
    import capo_eks.types.string


class WorkloadIdentityConfigRequest(TypedDict, closed=True):
    enabled: NotRequired["capo_eks.types.boxed_boolean.BoxedBoolean"]
    """<p>Whether workload identity is enabled for the association. This value is required when you include <code>workloadIdentityConfig</code> in a create request. When you update an association, omit this value to keep the current value.</p>"""
    template_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the IAM workload identity template to use for the association. The template defines how attested facts about the workload, such as its Kubernetes namespace, service account, and Pod, are rendered into the workload's SPIFFE ID. The template's policy defines the attestation that a Pod must satisfy to receive a workload identity.</p> <p>The template must be in the same Amazon Web Services account as the cluster. Provide <code>templateArn</code> and <code>providerArn</code> together.</p>"""
    provider_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the IAM Workload Identity Provider to use for the association. The provider is the authority that issues the workload's identity context. It can be in the same Amazon Web Services account as the cluster, or it can be an organization-level provider. Provide <code>providerArn</code> and <code>templateArn</code> together.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: WorkloadIdentityConfigRequest) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    if "template_arn" in value:
        out["templateArn"] = value["template_arn"]
    if "provider_arn" in value:
        out["providerArn"] = value["provider_arn"]
    return out


def deserialize_json(data: dict) -> WorkloadIdentityConfigRequest:
    out: WorkloadIdentityConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    if data.get("templateArn") is not None:
        out["template_arn"] = data["templateArn"]
    if data.get("providerArn") is not None:
        out["provider_arn"] = data["providerArn"]
    return out
