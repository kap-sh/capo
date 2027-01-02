"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#EksDeploymentSourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.eks_cluster_arn
    import capo_agent_registry_control.types.kubernetes_label_value
    import capo_agent_registry_control.types.kubernetes_namespace
    import capo_agent_registry_control.types.kubernetes_object_name
    import capo_agent_registry_control.types.workload_identity_template_arn


class EksDeploymentSourceDetails(TypedDict, closed=True):
    cluster_arn: "capo_agent_registry_control.types.eks_cluster_arn.EksClusterArn"
    """<p>The Amazon Resource Name (ARN) of the Amazon Elastic Kubernetes Service (Amazon EKS) cluster that runs the Deployment.</p>"""
    namespace: (
        "capo_agent_registry_control.types.kubernetes_namespace.KubernetesNamespace"
    )
    """<p>The Kubernetes namespace of the Deployment.</p>"""
    deployment_name: (
        "capo_agent_registry_control.types.kubernetes_object_name.KubernetesObjectName"
    )
    """<p>The name of the Kubernetes Deployment.</p>"""
    service_account_name: NotRequired[
        "capo_agent_registry_control.types.kubernetes_object_name.KubernetesObjectName"
    ]
    """<p>The Kubernetes service account that the Deployment's pods run as. Absent when the pod template does not set one, in which case the pods run as the namespace's default service account.</p>"""
    workload_type: (
        "capo_agent_registry_control.types.kubernetes_label_value.KubernetesLabelValue"
    )
    """<p>The value of the <code>agent-registry.amazonaws.com/workload-type</code> label on the Deployment. The registry record type is derived from this value.</p>"""
    workload_identity_template_arn: NotRequired[
        "capo_agent_registry_control.types.workload_identity_template_arn.WorkloadIdentityTemplateArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM workload identity template of the Amazon EKS Pod Identity association for the Deployment's service account. Absent when the service account has no association, the association has no template, or its workload identity is disabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EksDeploymentSourceDetails) -> dict:
    out: dict = {}
    out["clusterArn"] = value["cluster_arn"]
    out["namespace"] = value["namespace"]
    out["deploymentName"] = value["deployment_name"]
    if "service_account_name" in value:
        out["serviceAccountName"] = value["service_account_name"]
    out["workloadType"] = value["workload_type"]
    if "workload_identity_template_arn" in value:
        out["workloadIdentityTemplateArn"] = value["workload_identity_template_arn"]
    return out


def _deserialize_json(data: dict) -> EksDeploymentSourceDetails:
    out: EksDeploymentSourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    else:
        out["namespace"] = ""
    if data.get("deploymentName") is not None:
        out["deployment_name"] = data["deploymentName"]
    else:
        out["deployment_name"] = ""
    if data.get("serviceAccountName") is not None:
        out["service_account_name"] = data["serviceAccountName"]
    if data.get("workloadType") is not None:
        out["workload_type"] = data["workloadType"]
    else:
        out["workload_type"] = ""
    if data.get("workloadIdentityTemplateArn") is not None:
        out["workload_identity_template_arn"] = data["workloadIdentityTemplateArn"]
    return out
