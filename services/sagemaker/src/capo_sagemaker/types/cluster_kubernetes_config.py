"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterKubernetesConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_kubernetes_labels
    import capo_sagemaker.types.cluster_kubernetes_taints


class ClusterKubernetesConfig(TypedDict, closed=True):
    labels: NotRequired[
        "capo_sagemaker.types.cluster_kubernetes_labels.ClusterKubernetesLabels"
    ]
    """<p>Key-value pairs of labels to be applied to cluster nodes.</p>"""
    taints: NotRequired[
        "capo_sagemaker.types.cluster_kubernetes_taints.ClusterKubernetesTaints"
    ]
    """<p>List of taints to be applied to cluster nodes.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterKubernetesConfig) -> dict:
    out: dict = {}
    if "labels" in value:
        import capo_sagemaker.types.cluster_kubernetes_labels

        out["Labels"] = (
            capo_sagemaker.types.cluster_kubernetes_labels._serialize_aws_json_1_1(
                value["labels"]
            )
        )
    if "taints" in value:
        import capo_sagemaker.types.cluster_kubernetes_taints

        out["Taints"] = (
            capo_sagemaker.types.cluster_kubernetes_taints._serialize_aws_json_1_1(
                value["taints"]
            )
        )
    return out
