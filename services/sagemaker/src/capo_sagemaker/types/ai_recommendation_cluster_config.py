"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationClusterConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_cluster_arn
    import capo_sagemaker.types.ai_recommendation_compute_allowance
    import capo_sagemaker.types.ai_recommendation_namespace
    import capo_sagemaker.types.ai_recommendation_priority_name
    import capo_sagemaker.types.ai_recommendation_queue_name


class AIRecommendationClusterConfig(TypedDict, closed=True):
    cluster_arn: NotRequired[
        "capo_sagemaker.types.ai_recommendation_cluster_arn.AIRecommendationClusterArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the HyperPod cluster. The cluster must be in the same Amazon Web Services Region as the job.</p>"""
    namespace: NotRequired[
        "capo_sagemaker.types.ai_recommendation_namespace.AIRecommendationNamespace"
    ]
    """<p>The Kubernetes namespace that candidate deployments are created in. If the cluster uses HyperPod task governance, specify the team's namespace. System namespaces, such as <code>default</code> and any namespace that starts with <code>kube-</code>, aren't allowed.</p>"""
    queue_name: NotRequired[
        "capo_sagemaker.types.ai_recommendation_queue_name.AIRecommendationQueueName"
    ]
    """<p>The name of the Kueue local queue that candidate deployments are admitted through under HyperPod task governance. If you omit it and the namespace is a team's namespace, SageMaker AI uses that team's local queue. If you omit it and the namespace isn't a team's namespace, the job runs without task governance.</p>"""
    priority_class_name: NotRequired[
        "capo_sagemaker.types.ai_recommendation_priority_name.AIRecommendationPriorityName"
    ]
    """<p>The name of the Kueue workload priority class that candidate deployments are admitted at under HyperPod task governance. If the job runs without task governance, SageMaker AI refuses a job that specifies it. The class must exist on the cluster and have a value of 0 or less. Otherwise, SageMaker AI refuses the job. If you omit it, candidates are admitted at priority 0. Kueue can preempt other workloads to admit a candidate, as the team's queue allows.</p>"""
    compute_allowance: NotRequired[
        "capo_sagemaker.types.ai_recommendation_compute_allowance.AIRecommendationComputeAllowance"
    ]
    """<p>The cluster capacity that the job can use for its benchmarks while it runs. It limits the job within the team's HyperPod compute quota without changing the quota.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIRecommendationClusterConfig) -> dict:
    out: dict = {}
    if "cluster_arn" in value:
        out["ClusterArn"] = value["cluster_arn"]
    if "namespace" in value:
        out["Namespace"] = value["namespace"]
    if "queue_name" in value:
        out["QueueName"] = value["queue_name"]
    if "priority_class_name" in value:
        out["PriorityClassName"] = value["priority_class_name"]
    if "compute_allowance" in value:
        import capo_sagemaker.types.ai_recommendation_compute_allowance

        out["ComputeAllowance"] = (
            capo_sagemaker.types.ai_recommendation_compute_allowance._serialize_aws_json_1_1(
                value["compute_allowance"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationClusterConfig:
    out: AIRecommendationClusterConfig = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("QueueName") is not None:
        out["queue_name"] = data["QueueName"]
    if data.get("PriorityClassName") is not None:
        out["priority_class_name"] = data["PriorityClassName"]
    if data.get("ComputeAllowance") is not None:
        import capo_sagemaker.types.ai_recommendation_compute_allowance

        out["compute_allowance"] = (
            capo_sagemaker.types.ai_recommendation_compute_allowance._deserialize_aws_json_1_1(
                data["ComputeAllowance"]
            )
        )
    return out
