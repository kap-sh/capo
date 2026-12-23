"""Generated from Smithy shape ``com.amazonaws.securityhub#CreateProviderDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_mode
    import capo_securityhub.types.auto_deployment_region_list
    import capo_securityhub.types.auto_deployment_resource_id
    import capo_securityhub.types.capability_id
    import capo_securityhub.types.client_token
    import capo_securityhub.types.cross_account_role_arn_list
    import capo_securityhub.types.deployment_parameter_list
    import capo_securityhub.types.deployment_targets
    import capo_securityhub.types.iam_role_arn
    import capo_securityhub.types.tag_map


class CreateProviderDeploymentRequest(TypedDict, closed=True):
    tenant_id: NotRequired[
        "capo_securityhub.types.auto_deployment_resource_id.AutoDeploymentResourceId"
    ]
    """<p>The identifier of the provider tenant to create the deployment for. The tenant must be in your account.</p>"""
    capability_id: NotRequired["capo_securityhub.types.capability_id.CapabilityId"]
    """<p>The identifier of the capability to include in the provider deployment. The capability must belong to the product of the tenant that you specify in <code>TenantId</code>. For the capabilities of each product, see <a href="https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment.html#securityhub-v2-extended-plan-deployment-supported-products">Supported products</a> in the <i>Security Hub User Guide</i>.</p>"""
    deployment_targets: NotRequired[
        "capo_securityhub.types.deployment_targets.DeploymentTargets"
    ]
    """<p>The organizational units (OUs) or the organization root to deploy to.</p>"""
    target_regions: NotRequired[
        "capo_securityhub.types.auto_deployment_region_list.AutoDeploymentRegionList"
    ]
    """<p>The Amazon Web Services Regions to deploy to. If the capability supports multiple Regions, specify 1–50 unique Regions. Otherwise, specify only the Region of the endpoint that you call.</p>"""
    deployment_parameters: NotRequired[
        "capo_securityhub.types.deployment_parameter_list.DeploymentParameterList"
    ]
    """<p>Values for the parameters of the capability template, as key-value pairs. You can specify up to 100 parameters. Security Hub validates the parameters against the capability template. For the parameters of each capability, see <a href="https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-setup.html#securityhub-v2-extended-plan-deployment-prereqs-provider-keys">Tenant data and deployment parameters</a> in the <i>Security Hub User Guide</i>.</p>"""
    auto_deployment_mode: NotRequired[
        "capo_securityhub.types.auto_deployment_mode.AutoDeploymentMode"
    ]
    """<p>Specifies whether Security Hub starts the deployment automatically. If the value is <code>ENABLED</code>, Security Hub starts the deployment after the provider completes the provisioning. If the value is <code>DISABLED</code>, you start the deployment with <code>StartProviderDeployment</code>.</p>"""
    invoker_role_arn: NotRequired["capo_securityhub.types.iam_role_arn.IamRoleArn"]
    """<p>The ARN of the deployment invoker role. The principal that calls this operation must have <code>iam:PassRole</code> permission on this role. For more information, see <a href="https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-prereqs.html">Prerequisites for auto deployment of Extended plan products</a> in the <i>Security Hub User Guide</i>.</p>"""
    cross_account_role_arns: NotRequired[
        "capo_securityhub.types.cross_account_role_arn_list.CrossAccountRoleArnList"
    ]
    """<p>The ARN of a role in the management account of your organization. Security Hub assumes this role by chaining from the deployment invoker role. If the capability deploys from the management account, you must specify this parameter. Otherwise, don't specify it. For the account that each capability deploys from, see <a href="https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment.html#securityhub-v2-extended-plan-deployment-supported-products">Supported products</a> in the <i>Security Hub User Guide</i>.</p>"""
    client_token: NotRequired["capo_securityhub.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again.</p>"""
    tags: NotRequired["capo_securityhub.types.tag_map.TagMap"]
    """<p>The tags to add to the provider deployment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateProviderDeploymentRequest) -> dict:
    out: dict = {}
    if "tenant_id" in value:
        out["TenantId"] = value["tenant_id"]
    if "capability_id" in value:
        out["CapabilityId"] = value["capability_id"]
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
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_securityhub.types.tag_map

        out["Tags"] = capo_securityhub.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateProviderDeploymentRequest:
    out: CreateProviderDeploymentRequest = {}  # type: ignore[typeddict-item]
    if data.get("TenantId") is not None:
        out["tenant_id"] = data["TenantId"]
    if data.get("CapabilityId") is not None:
        out["capability_id"] = data["CapabilityId"]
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
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Tags") is not None:
        import capo_securityhub.types.tag_map

        out["tags"] = capo_securityhub.types.tag_map.deserialize_json(data["Tags"])
    return out
