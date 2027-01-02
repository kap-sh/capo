"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_cluster_arn
    import capo_sagemaker.types.global_inference_gateway_kubernetes_namespace
    import capo_sagemaker.types.global_inference_gateway_kubernetes_resource_name


class GlobalInferenceGatewayMember(TypedDict, closed=True):
    name: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_kubernetes_resource_name.GlobalInferenceGatewayKubernetesResourceName"
    ]
    """<p>The name of the <code>InferenceGatewayConfig</code> resource that defines the in-cluster inference gateway.</p>"""
    namespace: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_kubernetes_namespace.GlobalInferenceGatewayKubernetesNamespace"
    ]
    """<p>The Kubernetes namespace of the in-cluster inference gateway.</p>"""
    cluster_arn: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_cluster_arn.GlobalInferenceGatewayClusterArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster that runs the in-cluster inference gateway. The cluster must be in the same account and partition as the global inference gateway. It can be in a different Region, but not in an opt-in Region.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlobalInferenceGatewayMember) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "namespace" in value:
        out["Namespace"] = value["namespace"]
    if "cluster_arn" in value:
        out["ClusterArn"] = value["cluster_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> GlobalInferenceGatewayMember:
    out: GlobalInferenceGatewayMember = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    return out
