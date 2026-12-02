"""Generated from Smithy shape ``com.amazonaws.sagemaker#AddInferenceGatewayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_cluster_arn
    import capo_sagemaker.types.global_inference_gateway_identifier
    import capo_sagemaker.types.global_inference_gateway_kubernetes_namespace
    import capo_sagemaker.types.global_inference_gateway_kubernetes_resource_name


class AddInferenceGatewayRequest(TypedDict, closed=True):
    identifier: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_identifier.GlobalInferenceGatewayIdentifier"
    ]
    """<p>The name, Amazon Resource Name (ARN), or ID of the global inference gateway.</p>"""
    cluster_arn: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_cluster_arn.GlobalInferenceGatewayClusterArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster that runs the in-cluster inference gateway. The cluster must be in the same account and partition as the global inference gateway. It can be in a different Region, but not in an opt-in Region.</p>"""
    namespace: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_kubernetes_namespace.GlobalInferenceGatewayKubernetesNamespace"
    ]
    """<p>The Kubernetes namespace of the in-cluster inference gateway.</p>"""
    name: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_kubernetes_resource_name.GlobalInferenceGatewayKubernetesResourceName"
    ]
    """<p>The name of the <code>InferenceGatewayConfig</code> resource that defines the in-cluster inference gateway.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AddInferenceGatewayRequest) -> dict:
    out: dict = {}
    if "identifier" in value:
        out["Identifier"] = value["identifier"]
    if "cluster_arn" in value:
        out["ClusterArn"] = value["cluster_arn"]
    if "namespace" in value:
        out["Namespace"] = value["namespace"]
    if "name" in value:
        out["Name"] = value["name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AddInferenceGatewayRequest:
    out: AddInferenceGatewayRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
