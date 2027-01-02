"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#Service``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.account_id
    import capo_resiliencehubv2.types.achievability
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.assessment_cost
    import capo_resiliencehubv2.types.assessment_status
    import capo_resiliencehubv2.types.associated_system_list
    import capo_resiliencehubv2.types.dependency_discovery_config
    import capo_resiliencehubv2.types.dev_ops_agent_configuration_view
    import capo_resiliencehubv2.types.effective_policy_values
    import capo_resiliencehubv2.types.entity_name
    import capo_resiliencehubv2.types.kms_key_id
    import capo_resiliencehubv2.types.long_description
    import capo_resiliencehubv2.types.organization_id
    import capo_resiliencehubv2.types.ou_id
    import capo_resiliencehubv2.types.permission_model
    import capo_resiliencehubv2.types.region_list
    import capo_resiliencehubv2.types.resilience_score
    import capo_resiliencehubv2.types.resource_discovery_status
    import capo_resiliencehubv2.types.service_report_configuration
    import capo_resiliencehubv2.types.tag_map


class Service(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    name: "capo_resiliencehubv2.types.entity_name.EntityName"
    description: NotRequired[
        "capo_resiliencehubv2.types.long_description.LongDescription"
    ]
    associated_systems: NotRequired[
        "capo_resiliencehubv2.types.associated_system_list.AssociatedSystemList"
    ]
    """<p>The systems associated with the service.</p>"""
    policy_arn: NotRequired["capo_resiliencehubv2.types.arn.Arn"]
    regions: NotRequired["capo_resiliencehubv2.types.region_list.RegionList"]
    """<p>The Regions where the service operates.</p>"""
    permission_model: NotRequired[
        "capo_resiliencehubv2.types.permission_model.PermissionModel"
    ]
    """<p>The permission model for the service.</p>"""
    dependency_discovery: NotRequired[
        "capo_resiliencehubv2.types.dependency_discovery_config.DependencyDiscoveryConfig"
    ]
    """<p>The dependency discovery configuration for the service.</p>"""
    effective_policy_values: NotRequired[
        "capo_resiliencehubv2.types.effective_policy_values.EffectivePolicyValues"
    ]
    """<p>The effective policy values for the service.</p>"""
    achievability: NotRequired["capo_resiliencehubv2.types.achievability.Achievability"]
    """<p>The achievability status of the service's resilience targets.</p>"""
    report_configuration: NotRequired[
        "capo_resiliencehubv2.types.service_report_configuration.ServiceReportConfiguration"
    ]
    kms_key_id: NotRequired["capo_resiliencehubv2.types.kms_key_id.KmsKeyId"]
    tags: NotRequired["capo_resiliencehubv2.types.tag_map.TagMap"]
    estimated_assessment_cost: NotRequired[
        "capo_resiliencehubv2.types.assessment_cost.AssessmentCost"
    ]
    """<p>The estimated cost of running an assessment on the service.</p>"""
    resource_discovery: NotRequired[
        "capo_resiliencehubv2.types.resource_discovery_status.ResourceDiscoveryStatus"
    ]
    """<p>The resource discovery status for the service.</p>"""
    assessment_status: NotRequired[
        "capo_resiliencehubv2.types.assessment_status.AssessmentStatus"
    ]
    """<p>The current assessment status of the service.</p>"""
    rerun_assessment: NotRequired["bool"]
    """<p>Indicates whether the assessment should be rerun.</p>"""
    open_findings_count: NotRequired["int"]
    """<p>The number of open findings for the service.</p>"""
    resolved_findings_count: NotRequired["int"]
    """<p>The number of resolved findings for the service.</p>"""
    organization_id: NotRequired[
        "capo_resiliencehubv2.types.organization_id.OrganizationId"
    ]
    """<p>The AWS Organizations identifier for the service.</p>"""
    ou_id: NotRequired["capo_resiliencehubv2.types.ou_id.OuId"]
    """<p>The organizational unit (OU) identifier for the service.</p>"""
    account_id: NotRequired["capo_resiliencehubv2.types.account_id.AccountId"]
    """<p>The AWS account ID that owns the service.</p>"""
    dev_ops_agent_configuration: NotRequired[
        "capo_resiliencehubv2.types.dev_ops_agent_configuration_view.DevOpsAgentConfigurationView"
    ]
    """<p>The current DevOps Agent integration state for the service.</p>"""
    resilience_score: NotRequired[
        "capo_resiliencehubv2.types.resilience_score.ResilienceScore"
    ]
    """<p>The resilience score of the service.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the service was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the service was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Service:
    out: Service = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    else:
        out["service_arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("associatedSystems") is not None:
        import capo_resiliencehubv2.types.associated_system_list

        out["associated_systems"] = (
            capo_resiliencehubv2.types.associated_system_list._deserialize_json(
                data["associatedSystems"]
            )
        )
    if data.get("policyArn") is not None:
        out["policy_arn"] = data["policyArn"]
    if data.get("regions") is not None:
        import capo_resiliencehubv2.types.region_list

        out["regions"] = capo_resiliencehubv2.types.region_list._deserialize_json(
            data["regions"]
        )
    if data.get("permissionModel") is not None:
        import capo_resiliencehubv2.types.permission_model

        out["permission_model"] = (
            capo_resiliencehubv2.types.permission_model._deserialize_json(
                data["permissionModel"]
            )
        )
    if data.get("dependencyDiscovery") is not None:
        import capo_resiliencehubv2.types.dependency_discovery_config

        out["dependency_discovery"] = (
            capo_resiliencehubv2.types.dependency_discovery_config._deserialize_json(
                data["dependencyDiscovery"]
            )
        )
    if data.get("effectivePolicyValues") is not None:
        import capo_resiliencehubv2.types.effective_policy_values

        out["effective_policy_values"] = (
            capo_resiliencehubv2.types.effective_policy_values._deserialize_json(
                data["effectivePolicyValues"]
            )
        )
    if data.get("achievability") is not None:
        import capo_resiliencehubv2.types.achievability

        out["achievability"] = (
            capo_resiliencehubv2.types.achievability._deserialize_json(
                data["achievability"]
            )
        )
    if data.get("reportConfiguration") is not None:
        import capo_resiliencehubv2.types.service_report_configuration

        out["report_configuration"] = (
            capo_resiliencehubv2.types.service_report_configuration._deserialize_json(
                data["reportConfiguration"]
            )
        )
    if data.get("kmsKeyId") is not None:
        out["kms_key_id"] = data["kmsKeyId"]
    if data.get("tags") is not None:
        import capo_resiliencehubv2.types.tag_map

        out["tags"] = capo_resiliencehubv2.types.tag_map._deserialize_json(data["tags"])
    if data.get("estimatedAssessmentCost") is not None:
        import capo_resiliencehubv2.types.assessment_cost

        out["estimated_assessment_cost"] = (
            capo_resiliencehubv2.types.assessment_cost._deserialize_json(
                data["estimatedAssessmentCost"]
            )
        )
    if data.get("resourceDiscovery") is not None:
        import capo_resiliencehubv2.types.resource_discovery_status

        out["resource_discovery"] = (
            capo_resiliencehubv2.types.resource_discovery_status._deserialize_json(
                data["resourceDiscovery"]
            )
        )
    if data.get("assessmentStatus") is not None:
        import capo_resiliencehubv2.types.assessment_status

        out["assessment_status"] = (
            capo_resiliencehubv2.types.assessment_status._deserialize_json(
                data["assessmentStatus"]
            )
        )
    if data.get("rerunAssessment") is not None:
        out["rerun_assessment"] = data["rerunAssessment"]
    if data.get("openFindingsCount") is not None:
        out["open_findings_count"] = data["openFindingsCount"]
    if data.get("resolvedFindingsCount") is not None:
        out["resolved_findings_count"] = data["resolvedFindingsCount"]
    if data.get("organizationId") is not None:
        out["organization_id"] = data["organizationId"]
    if data.get("ouId") is not None:
        out["ou_id"] = data["ouId"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("devOpsAgentConfiguration") is not None:
        import capo_resiliencehubv2.types.dev_ops_agent_configuration_view

        out["dev_ops_agent_configuration"] = (
            capo_resiliencehubv2.types.dev_ops_agent_configuration_view._deserialize_json(
                data["devOpsAgentConfiguration"]
            )
        )
    if data.get("resilienceScore") is not None:
        import capo_resiliencehubv2.types.resilience_score

        out["resilience_score"] = (
            capo_resiliencehubv2.types.resilience_score._deserialize_json(
                data["resilienceScore"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["created_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp._deserialize_json(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["updated_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    return out


def _redact_sensitive(value: Service) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
