"""Generated from Smithy shape ``com.amazonaws.securityhub#ProviderDeploymentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_mode
    import capo_securityhub.types.auto_deployment_resource_arn
    import capo_securityhub.types.auto_deployment_resource_id
    import capo_securityhub.types.capability_id
    import capo_securityhub.types.capability_version
    import capo_securityhub.types.deployment_status
    import capo_securityhub.types.product_id
    import capo_securityhub.types.timestamp


class ProviderDeploymentSummary(TypedDict, closed=True):
    deployment_id: NotRequired[
        "capo_securityhub.types.auto_deployment_resource_id.AutoDeploymentResourceId"
    ]
    """<p>The unique identifier of the provider deployment.</p>"""
    deployment_arn: NotRequired[
        "capo_securityhub.types.auto_deployment_resource_arn.AutoDeploymentResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the provider deployment.</p>"""
    tenant_id: NotRequired[
        "capo_securityhub.types.auto_deployment_resource_id.AutoDeploymentResourceId"
    ]
    """<p>The identifier of the provider tenant that the deployment is for.</p>"""
    product_id: NotRequired["capo_securityhub.types.product_id.ProductId"]
    """<p>The identifier of the Extended plan product that the deployment is for.</p>"""
    capability_id: NotRequired["capo_securityhub.types.capability_id.CapabilityId"]
    """<p>The identifier of the capability that the deployment deploys.</p>"""
    capability_version: NotRequired[
        "capo_securityhub.types.capability_version.CapabilityVersion"
    ]
    """<p>The version of the capability template that the deployment uses.</p>"""
    deployment_status: NotRequired[
        "capo_securityhub.types.deployment_status.DeploymentStatus"
    ]
    """<p>The status of the deployment. For the meaning of each status, see <a href="https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-status">Deployment statuses</a> in the <i>Security Hub User Guide</i>.</p>"""
    auto_deployment_mode: NotRequired[
        "capo_securityhub.types.auto_deployment_mode.AutoDeploymentMode"
    ]
    """<p>Shows whether Security Hub starts the deployment automatically after the provider completes the provisioning.</p>"""
    created_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The date and time when the deployment was created.</p> <p>For more information about the validation and formatting of timestamp fields in Security Hub, see <a href="https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps">Timestamps</a>.</p>"""
    updated_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The date and time when the deployment was last updated.</p> <p>For more information about the validation and formatting of timestamp fields in Security Hub, see <a href="https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps">Timestamps</a>.</p>"""
    started_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The date and time when the most recent deployment started.</p> <p>For more information about the validation and formatting of timestamp fields in Security Hub, see <a href="https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps">Timestamps</a>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProviderDeploymentSummary:
    out: ProviderDeploymentSummary = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentId") is not None:
        out["deployment_id"] = data["DeploymentId"]
    if data.get("DeploymentArn") is not None:
        out["deployment_arn"] = data["DeploymentArn"]
    if data.get("TenantId") is not None:
        out["tenant_id"] = data["TenantId"]
    if data.get("ProductId") is not None:
        out["product_id"] = data["ProductId"]
    if data.get("CapabilityId") is not None:
        out["capability_id"] = data["CapabilityId"]
    if data.get("CapabilityVersion") is not None:
        out["capability_version"] = data["CapabilityVersion"]
    if data.get("DeploymentStatus") is not None:
        import capo_securityhub.types.deployment_status

        out["deployment_status"] = (
            capo_securityhub.types.deployment_status._deserialize_json(
                data["DeploymentStatus"]
            )
        )
    if data.get("AutoDeploymentMode") is not None:
        import capo_securityhub.types.auto_deployment_mode

        out["auto_deployment_mode"] = (
            capo_securityhub.types.auto_deployment_mode._deserialize_json(
                data["AutoDeploymentMode"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["created_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["updated_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    if data.get("StartedAt") is not None:
        import capo_securityhub.types.timestamp

        out["started_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["StartedAt"]
        )
    return out
