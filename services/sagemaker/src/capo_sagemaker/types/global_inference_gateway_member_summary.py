"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayMemberSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_cluster_arn
    import capo_sagemaker.types.global_inference_gateway_failure_reason
    import capo_sagemaker.types.global_inference_gateway_kubernetes_namespace
    import capo_sagemaker.types.global_inference_gateway_kubernetes_resource_name
    import capo_sagemaker.types.global_inference_gateway_member_status


class GlobalInferenceGatewayMemberSummary(TypedDict, closed=True):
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
    """<p>The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster that runs the in-cluster inference gateway.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_member_status.GlobalInferenceGatewayMemberStatus"
    ]
    """<p>The status of the in-cluster inference gateway in the global inference gateway. This status describes the membership in the global inference gateway, not the health of the in-cluster inference gateway.</p>"""
    failure_reason: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_failure_reason.GlobalInferenceGatewayFailureReason"
    ]
    """The reason that adding or removing the in-cluster inference gateway failed. This value is set only when the status is `FAILED`."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GlobalInferenceGatewayMemberSummary) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "namespace" in value:
        out["Namespace"] = value["namespace"]
    if "cluster_arn" in value:
        out["ClusterArn"] = value["cluster_arn"]
    if "status" in value:
        import capo_sagemaker.types.global_inference_gateway_member_status

        out["Status"] = (
            capo_sagemaker.types.global_inference_gateway_member_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "failure_reason" in value:
        out["FailureReason"] = value["failure_reason"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GlobalInferenceGatewayMemberSummary:
    out: GlobalInferenceGatewayMemberSummary = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.global_inference_gateway_member_status

        out["status"] = (
            capo_sagemaker.types.global_inference_gateway_member_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out
