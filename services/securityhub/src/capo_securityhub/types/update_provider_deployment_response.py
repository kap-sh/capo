"""Generated from Smithy shape ``com.amazonaws.securityhub#UpdateProviderDeploymentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_mode
    import capo_securityhub.types.auto_deployment_region_list
    import capo_securityhub.types.auto_deployment_resource_arn
    import capo_securityhub.types.auto_deployment_resource_id
    import capo_securityhub.types.auto_deployment_status_reason
    import capo_securityhub.types.capability_id
    import capo_securityhub.types.capability_version
    import capo_securityhub.types.cross_account_role_arn_list
    import capo_securityhub.types.deployment_parameter_list
    import capo_securityhub.types.deployment_resource_arn
    import capo_securityhub.types.deployment_status
    import capo_securityhub.types.deployment_targets
    import capo_securityhub.types.iam_role_arn
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.product_id
    import capo_securityhub.types.timestamp


class UpdateProviderDeploymentResponse(TypedDict, closed=True):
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
    deployment_targets: NotRequired[
        "capo_securityhub.types.deployment_targets.DeploymentTargets"
    ]
    """<p>The organizational units (OUs) or the organization root that the deployment targets.</p>"""
    target_regions: NotRequired[
        "capo_securityhub.types.auto_deployment_region_list.AutoDeploymentRegionList"
    ]
    """<p>The Amazon Web Services Regions that the deployment targets.</p>"""
    deployment_parameters: NotRequired[
        "capo_securityhub.types.deployment_parameter_list.DeploymentParameterList"
    ]
    """<p>The values that you specified for the parameters of the capability template.</p>"""
    auto_deployment_mode: NotRequired[
        "capo_securityhub.types.auto_deployment_mode.AutoDeploymentMode"
    ]
    """<p>Shows whether Security Hub starts the deployment automatically after the provider completes the provisioning.</p>"""
    invoker_role_arn: NotRequired["capo_securityhub.types.iam_role_arn.IamRoleArn"]
    """<p>The ARN of the deployment invoker role.</p>"""
    cross_account_role_arns: NotRequired[
        "capo_securityhub.types.cross_account_role_arn_list.CrossAccountRoleArnList"
    ]
    """<p>The ARN of the management account role. This parameter is present only if the deployment uses a management account role.</p>"""
    deployment_status: NotRequired[
        "capo_securityhub.types.deployment_status.DeploymentStatus"
    ]
    """<p>The status of the deployment. For the meaning of each status, see <a href="https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-status">Deployment statuses</a> in the <i>Security Hub User Guide</i>.</p>"""
    deployment_status_reason: NotRequired[
        "capo_securityhub.types.auto_deployment_status_reason.AutoDeploymentStatusReason"
    ]
    """<p>Describes why the deployment is in a failed status. This parameter is present when <code>DeploymentStatus</code> is <code>CAPABILITY_PROVISIONING_FAILED</code>, <code>DEPLOY_FAILED</code>, or <code>DELETE_FAILED</code>.</p>"""
    deployment_resource_arn: NotRequired[
        "capo_securityhub.types.deployment_resource_arn.DeploymentResourceArn"
    ]
    """<p>The ARN of the CloudFormation stack that the deployment creates. This parameter is present only after the deployment starts for the first time.</p>"""
    deployment_request_token: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The <code>ClientRequestToken</code> that Security Hub passed to CloudFormation when it last started the deployment. Use this token to find the matching CloudFormation stack operation.</p>"""
    started_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The date and time when the most recent deployment started.</p> <p>For more information about the validation and formatting of timestamp fields in Security Hub, see <a href="https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps">Timestamps</a>.</p>"""
    created_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The date and time when the deployment was created.</p> <p>For more information about the validation and formatting of timestamp fields in Security Hub, see <a href="https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps">Timestamps</a>.</p>"""
    updated_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The date and time when the deployment was last updated.</p> <p>For more information about the validation and formatting of timestamp fields in Security Hub, see <a href="https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps">Timestamps</a>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateProviderDeploymentResponse) -> dict:
    out: dict = {}
    if "deployment_id" in value:
        out["DeploymentId"] = value["deployment_id"]
    if "deployment_arn" in value:
        out["DeploymentArn"] = value["deployment_arn"]
    if "tenant_id" in value:
        out["TenantId"] = value["tenant_id"]
    if "product_id" in value:
        out["ProductId"] = value["product_id"]
    if "capability_id" in value:
        out["CapabilityId"] = value["capability_id"]
    if "capability_version" in value:
        out["CapabilityVersion"] = value["capability_version"]
    if "deployment_targets" in value:
        import capo_securityhub.types.deployment_targets

        out["DeploymentTargets"] = (
            capo_securityhub.types.deployment_targets.serialize_json(
                value["deployment_targets"]
            )
        )
    if "target_regions" in value:
        import capo_securityhub.types.auto_deployment_region_list

        out["TargetRegions"] = (
            capo_securityhub.types.auto_deployment_region_list.serialize_json(
                value["target_regions"]
            )
        )
    if "deployment_parameters" in value:
        import capo_securityhub.types.deployment_parameter_list

        out["DeploymentParameters"] = (
            capo_securityhub.types.deployment_parameter_list.serialize_json(
                value["deployment_parameters"]
            )
        )
    if "auto_deployment_mode" in value:
        import capo_securityhub.types.auto_deployment_mode

        out["AutoDeploymentMode"] = (
            capo_securityhub.types.auto_deployment_mode.serialize_json(
                value["auto_deployment_mode"]
            )
        )
    if "invoker_role_arn" in value:
        out["InvokerRoleArn"] = value["invoker_role_arn"]
    if "cross_account_role_arns" in value:
        import capo_securityhub.types.cross_account_role_arn_list

        out["CrossAccountRoleArns"] = (
            capo_securityhub.types.cross_account_role_arn_list.serialize_json(
                value["cross_account_role_arns"]
            )
        )
    if "deployment_status" in value:
        import capo_securityhub.types.deployment_status

        out["DeploymentStatus"] = (
            capo_securityhub.types.deployment_status.serialize_json(
                value["deployment_status"]
            )
        )
    if "deployment_status_reason" in value:
        out["DeploymentStatusReason"] = value["deployment_status_reason"]
    if "deployment_resource_arn" in value:
        out["DeploymentResourceArn"] = value["deployment_resource_arn"]
    if "deployment_request_token" in value:
        out["DeploymentRequestToken"] = value["deployment_request_token"]
    if "started_at" in value:
        import capo_securityhub.types.timestamp

        out["StartedAt"] = capo_securityhub.types.timestamp.serialize_json(
            value["started_at"]
        )
    if "created_at" in value:
        import capo_securityhub.types.timestamp

        out["CreatedAt"] = capo_securityhub.types.timestamp.serialize_json(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_securityhub.types.timestamp

        out["UpdatedAt"] = capo_securityhub.types.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> UpdateProviderDeploymentResponse:
    out: UpdateProviderDeploymentResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("DeploymentTargets") is not None:
        import capo_securityhub.types.deployment_targets

        out["deployment_targets"] = (
            capo_securityhub.types.deployment_targets.deserialize_json(
                data["DeploymentTargets"]
            )
        )
    if data.get("TargetRegions") is not None:
        import capo_securityhub.types.auto_deployment_region_list

        out["target_regions"] = (
            capo_securityhub.types.auto_deployment_region_list.deserialize_json(
                data["TargetRegions"]
            )
        )
    if data.get("DeploymentParameters") is not None:
        import capo_securityhub.types.deployment_parameter_list

        out["deployment_parameters"] = (
            capo_securityhub.types.deployment_parameter_list.deserialize_json(
                data["DeploymentParameters"]
            )
        )
    if data.get("AutoDeploymentMode") is not None:
        import capo_securityhub.types.auto_deployment_mode

        out["auto_deployment_mode"] = (
            capo_securityhub.types.auto_deployment_mode.deserialize_json(
                data["AutoDeploymentMode"]
            )
        )
    if data.get("InvokerRoleArn") is not None:
        out["invoker_role_arn"] = data["InvokerRoleArn"]
    if data.get("CrossAccountRoleArns") is not None:
        import capo_securityhub.types.cross_account_role_arn_list

        out["cross_account_role_arns"] = (
            capo_securityhub.types.cross_account_role_arn_list.deserialize_json(
                data["CrossAccountRoleArns"]
            )
        )
    if data.get("DeploymentStatus") is not None:
        import capo_securityhub.types.deployment_status

        out["deployment_status"] = (
            capo_securityhub.types.deployment_status.deserialize_json(
                data["DeploymentStatus"]
            )
        )
    if data.get("DeploymentStatusReason") is not None:
        out["deployment_status_reason"] = data["DeploymentStatusReason"]
    if data.get("DeploymentResourceArn") is not None:
        out["deployment_resource_arn"] = data["DeploymentResourceArn"]
    if data.get("DeploymentRequestToken") is not None:
        out["deployment_request_token"] = data["DeploymentRequestToken"]
    if data.get("StartedAt") is not None:
        import capo_securityhub.types.timestamp

        out["started_at"] = capo_securityhub.types.timestamp.deserialize_json(
            data["StartedAt"]
        )
    if data.get("CreatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["created_at"] = capo_securityhub.types.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["updated_at"] = capo_securityhub.types.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    return out
