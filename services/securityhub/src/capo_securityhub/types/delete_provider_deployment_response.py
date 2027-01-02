"""Generated from Smithy shape ``com.amazonaws.securityhub#DeleteProviderDeploymentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_resource_arn
    import capo_securityhub.types.auto_deployment_resource_id
    import capo_securityhub.types.auto_deployment_status_reason
    import capo_securityhub.types.deployment_status


class DeleteProviderDeploymentResponse(TypedDict, closed=True):
    deployment_id: NotRequired[
        "capo_securityhub.types.auto_deployment_resource_id.AutoDeploymentResourceId"
    ]
    """<p>The unique identifier of the provider deployment.</p>"""
    deployment_arn: NotRequired[
        "capo_securityhub.types.auto_deployment_resource_arn.AutoDeploymentResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the provider deployment.</p>"""
    deployment_status: NotRequired[
        "capo_securityhub.types.deployment_status.DeploymentStatus"
    ]
    """<p>The status of the deployment after the delete request. For a new request, the value is <code>DELETING</code> if you started the deployment before, or <code>DELETED</code> if you didn't. For a repeated request with the same <code>ClientToken</code>, the value is the current status.</p>"""
    deployment_status_reason: NotRequired[
        "capo_securityhub.types.auto_deployment_status_reason.AutoDeploymentStatusReason"
    ]
    """<p>Describes why the deletion failed. This parameter is present when <code>DeploymentStatus</code> is <code>DELETE_FAILED</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteProviderDeploymentResponse:
    out: DeleteProviderDeploymentResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentId") is not None:
        out["deployment_id"] = data["DeploymentId"]
    if data.get("DeploymentArn") is not None:
        out["deployment_arn"] = data["DeploymentArn"]
    if data.get("DeploymentStatus") is not None:
        import capo_securityhub.types.deployment_status

        out["deployment_status"] = (
            capo_securityhub.types.deployment_status._deserialize_json(
                data["DeploymentStatus"]
            )
        )
    if data.get("DeploymentStatusReason") is not None:
        out["deployment_status_reason"] = data["DeploymentStatusReason"]
    return out
