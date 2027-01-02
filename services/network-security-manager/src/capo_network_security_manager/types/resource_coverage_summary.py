"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ResourceCoverageSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.account_id
    import capo_network_security_manager.types.arn
    import capo_network_security_manager.types.coverage_status
    import capo_network_security_manager.types.date_timestamp
    import capo_network_security_manager.types.deployment_arn_set
    import capo_network_security_manager.types.policy_firewall_type
    import capo_network_security_manager.types.scope_resource_type
    import capo_network_security_manager.types.service_resource_type


class ResourceCoverageSummary(TypedDict, closed=True):
    resource_arn: NotRequired["capo_network_security_manager.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the protected resource.</p>"""
    entity_type: NotRequired[
        "capo_network_security_manager.types.service_resource_type.ServiceResourceType"
    ]
    """<p>The type of the entity that covers the resource, such as <code>Policy</code>.</p>"""
    entity_arn: NotRequired["capo_network_security_manager.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the entity that covers the resource.</p>"""
    resource_owner_account_id: NotRequired[
        "capo_network_security_manager.types.account_id.AccountId"
    ]
    """<p>The AWS account ID that owns the protected resource. This can differ from the account that owns the entity.</p>"""
    resource_type: NotRequired[
        "capo_network_security_manager.types.scope_resource_type.ScopeResourceType"
    ]
    """<p>The type of the protected resource, in AWS CloudFormation format.</p>"""
    firewall_type: NotRequired[
        "capo_network_security_manager.types.policy_firewall_type.PolicyFirewallType"
    ]
    """<p>The firewall type of the policy that covers the resource. This is present when <code>entityType</code> is <code>Policy</code>.</p>"""
    coverage_status: NotRequired[
        "capo_network_security_manager.types.coverage_status.CoverageStatus"
    ]
    """<p>Specifies whether the entity contributes to the effective configuration of the resource for its firewall type. For firewall types that combine policies, such as AWS WAF and AWS Shield Advanced, every policy that covers the resource is <code>IN_EFFECT</code>. For firewall types that apply a single policy, only the highest-priority policy is <code>IN_EFFECT</code> and the others are <code>SUPERSEDED</code>.</p>"""
    deployment_arns: NotRequired[
        "capo_network_security_manager.types.deployment_arn_set.DeploymentArnSet"
    ]
    """<p>The Amazon Resource Names (ARNs) of the deployments through which the entity covers the resource.</p>"""
    updated_at: NotRequired[
        "capo_network_security_manager.types.date_timestamp.DateTimestamp"
    ]
    """<p>The time when AWS Network Security Manager last evaluated the coverage.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceCoverageSummary:
    out: ResourceCoverageSummary = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("entityType") is not None:
        import capo_network_security_manager.types.service_resource_type

        out["entity_type"] = (
            capo_network_security_manager.types.service_resource_type._deserialize_json(
                data["entityType"]
            )
        )
    if data.get("entityArn") is not None:
        out["entity_arn"] = data["entityArn"]
    if data.get("resourceOwnerAccountId") is not None:
        out["resource_owner_account_id"] = data["resourceOwnerAccountId"]
    if data.get("resourceType") is not None:
        import capo_network_security_manager.types.scope_resource_type

        out["resource_type"] = (
            capo_network_security_manager.types.scope_resource_type._deserialize_json(
                data["resourceType"]
            )
        )
    if data.get("firewallType") is not None:
        import capo_network_security_manager.types.policy_firewall_type

        out["firewall_type"] = (
            capo_network_security_manager.types.policy_firewall_type._deserialize_json(
                data["firewallType"]
            )
        )
    if data.get("coverageStatus") is not None:
        import capo_network_security_manager.types.coverage_status

        out["coverage_status"] = (
            capo_network_security_manager.types.coverage_status._deserialize_json(
                data["coverageStatus"]
            )
        )
    if data.get("deploymentArns") is not None:
        import capo_network_security_manager.types.deployment_arn_set

        out["deployment_arns"] = (
            capo_network_security_manager.types.deployment_arn_set._deserialize_json(
                data["deploymentArns"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_network_security_manager.types.date_timestamp

        out["updated_at"] = (
            capo_network_security_manager.types.date_timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    return out
