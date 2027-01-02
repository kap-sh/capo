"""Generated from Smithy shape ``com.amazonaws.batch#EksAttemptDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.eks_attempt_container_details
    import capo_batch.types.long
    import capo_batch.types.string


class EksAttemptDetail(TypedDict, closed=True):
    containers: NotRequired[
        "capo_batch.types.eks_attempt_container_details.EksAttemptContainerDetails"
    ]
    """<p>The details for the final status of the containers for this job attempt.</p>"""
    init_containers: NotRequired[
        "capo_batch.types.eks_attempt_container_details.EksAttemptContainerDetails"
    ]
    """<p>The details for the init containers.</p>"""
    eks_cluster_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the Amazon EKS cluster.</p>"""
    pod_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the pod for this job attempt.</p>"""
    pod_namespace: NotRequired["capo_batch.types.string.String"]
    """<p>The namespace of the Amazon EKS cluster that the pod exists in.</p>"""
    node_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the node for this job attempt.</p>"""
    started_at: NotRequired["capo_batch.types.long.Long"]
    """<p>The Unix timestamp (in milliseconds) for when the attempt was started (when the attempt transitioned from the <code>STARTING</code> state to the <code>RUNNING</code> state).</p>"""
    stopped_at: NotRequired["capo_batch.types.long.Long"]
    """<p>The Unix timestamp (in milliseconds) for when the attempt was stopped. This happens when the attempt transitioned from the <code>RUNNING</code> state to a terminal state, such as <code>SUCCEEDED</code> or <code>FAILED</code>.</p>"""
    status_reason: NotRequired["capo_batch.types.string.String"]
    """<p>A short, human-readable string to provide additional details for the current status of the job attempt.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EksAttemptDetail:
    out: EksAttemptDetail = {}  # type: ignore[typeddict-item]
    if data.get("containers") is not None:
        import capo_batch.types.eks_attempt_container_details

        out["containers"] = (
            capo_batch.types.eks_attempt_container_details._deserialize_json(
                data["containers"]
            )
        )
    if data.get("initContainers") is not None:
        import capo_batch.types.eks_attempt_container_details

        out["init_containers"] = (
            capo_batch.types.eks_attempt_container_details._deserialize_json(
                data["initContainers"]
            )
        )
    if data.get("eksClusterArn") is not None:
        out["eks_cluster_arn"] = data["eksClusterArn"]
    if data.get("podName") is not None:
        out["pod_name"] = data["podName"]
    if data.get("podNamespace") is not None:
        out["pod_namespace"] = data["podNamespace"]
    if data.get("nodeName") is not None:
        out["node_name"] = data["nodeName"]
    if data.get("startedAt") is not None:
        out["started_at"] = data["startedAt"]
    if data.get("stoppedAt") is not None:
        out["stopped_at"] = data["stoppedAt"]
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out
