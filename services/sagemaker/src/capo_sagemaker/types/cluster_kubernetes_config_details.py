"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterKubernetesConfigDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_kubernetes_labels
    import capo_sagemaker.types.cluster_kubernetes_taints


class ClusterKubernetesConfigDetails(TypedDict, closed=True):
    current_labels: NotRequired[
        "capo_sagemaker.types.cluster_kubernetes_labels.ClusterKubernetesLabels"
    ]
    """<p>The current labels applied to cluster nodes of an instance group.</p>"""
    desired_labels: NotRequired[
        "capo_sagemaker.types.cluster_kubernetes_labels.ClusterKubernetesLabels"
    ]
    """<p>The desired labels to be applied to cluster nodes of an instance group.</p>"""
    current_taints: NotRequired[
        "capo_sagemaker.types.cluster_kubernetes_taints.ClusterKubernetesTaints"
    ]
    """<p>The current taints applied to cluster nodes of an instance group.</p>"""
    desired_taints: NotRequired[
        "capo_sagemaker.types.cluster_kubernetes_taints.ClusterKubernetesTaints"
    ]
    """<p>The desired taints to be applied to cluster nodes of an instance group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterKubernetesConfigDetails:
    out: ClusterKubernetesConfigDetails = {}  # type: ignore[typeddict-item]
    if data.get("CurrentLabels") is not None:
        import capo_sagemaker.types.cluster_kubernetes_labels

        out["current_labels"] = (
            capo_sagemaker.types.cluster_kubernetes_labels._deserialize_aws_json_1_1(
                data["CurrentLabels"]
            )
        )
    if data.get("DesiredLabels") is not None:
        import capo_sagemaker.types.cluster_kubernetes_labels

        out["desired_labels"] = (
            capo_sagemaker.types.cluster_kubernetes_labels._deserialize_aws_json_1_1(
                data["DesiredLabels"]
            )
        )
    if data.get("CurrentTaints") is not None:
        import capo_sagemaker.types.cluster_kubernetes_taints

        out["current_taints"] = (
            capo_sagemaker.types.cluster_kubernetes_taints._deserialize_aws_json_1_1(
                data["CurrentTaints"]
            )
        )
    if data.get("DesiredTaints") is not None:
        import capo_sagemaker.types.cluster_kubernetes_taints

        out["desired_taints"] = (
            capo_sagemaker.types.cluster_kubernetes_taints._deserialize_aws_json_1_1(
                data["DesiredTaints"]
            )
        )
    return out
