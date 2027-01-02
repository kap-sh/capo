"""Generated from Smithy shape ``com.amazonaws.ecs#ServiceDeploymentBrief``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.service_deployment_status
    import capo_ecs.types.string
    import capo_ecs.types.timestamp


class ServiceDeploymentBrief(TypedDict, closed=True):
    service_deployment_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The ARN of the service deployment.</p>"""
    service_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The ARN of the service for this service deployment.</p>"""
    cluster_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The ARN of the cluster that hosts the service.</p>"""
    started_at: NotRequired["capo_ecs.types.timestamp.Timestamp"]
    """<p>The time that the service deployment statred. The format is yyyy-MM-dd HH:mm:ss.SSSSSS.</p>"""
    created_at: NotRequired["capo_ecs.types.timestamp.Timestamp"]
    """<p>The time that the service deployment was created. The format is yyyy-MM-dd HH:mm:ss.SSSSSS.</p>"""
    finished_at: NotRequired["capo_ecs.types.timestamp.Timestamp"]
    """<p>The time that the service deployment completed. The format is yyyy-MM-dd HH:mm:ss.SSSSSS.</p>"""
    target_service_revision_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The ARN of the service revision being deplyed.</p>"""
    status: NotRequired[
        "capo_ecs.types.service_deployment_status.ServiceDeploymentStatus"
    ]
    """<p>The status of the service deployment</p>"""
    status_reason: NotRequired["capo_ecs.types.string.String"]
    """<p>Information about why the service deployment is in the current status. For example, the circuit breaker detected a deployment failure.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ServiceDeploymentBrief:
    out: ServiceDeploymentBrief = {}  # type: ignore[typeddict-item]
    if data.get("serviceDeploymentArn") is not None:
        out["service_deployment_arn"] = data["serviceDeploymentArn"]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("startedAt") is not None:
        import capo_ecs.types.timestamp

        out["started_at"] = capo_ecs.types.timestamp._deserialize_aws_json_1_1(
            data["startedAt"]
        )
    if data.get("createdAt") is not None:
        import capo_ecs.types.timestamp

        out["created_at"] = capo_ecs.types.timestamp._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    if data.get("finishedAt") is not None:
        import capo_ecs.types.timestamp

        out["finished_at"] = capo_ecs.types.timestamp._deserialize_aws_json_1_1(
            data["finishedAt"]
        )
    if data.get("targetServiceRevisionArn") is not None:
        out["target_service_revision_arn"] = data["targetServiceRevisionArn"]
    if data.get("status") is not None:
        import capo_ecs.types.service_deployment_status

        out["status"] = (
            capo_ecs.types.service_deployment_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out
