"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.account_id
    import capo_resiliencehubv2.types.achievability
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.assessment_status
    import capo_resiliencehubv2.types.associated_system_list
    import capo_resiliencehubv2.types.dependency_discovery_config
    import capo_resiliencehubv2.types.dev_ops_agent_connection_status
    import capo_resiliencehubv2.types.dev_ops_agent_space_arn
    import capo_resiliencehubv2.types.entity_name
    import capo_resiliencehubv2.types.organization_id
    import capo_resiliencehubv2.types.ou_id
    import capo_resiliencehubv2.types.region_list
    import capo_resiliencehubv2.types.resilience_score_summary


class ServiceSummary(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    name: "capo_resiliencehubv2.types.entity_name.EntityName"
    associated_systems: NotRequired[
        "capo_resiliencehubv2.types.associated_system_list.AssociatedSystemList"
    ]
    """<p>The systems associated with the service.</p>"""
    regions: NotRequired["capo_resiliencehubv2.types.region_list.RegionList"]
    """<p>The Regions where the service operates.</p>"""
    policy_arn: NotRequired["capo_resiliencehubv2.types.arn.Arn"]
    assessment_status: NotRequired[
        "capo_resiliencehubv2.types.assessment_status.AssessmentStatus"
    ]
    """<p>The current assessment status of the service.</p>"""
    dev_ops_agent_status: NotRequired[
        "capo_resiliencehubv2.types.dev_ops_agent_connection_status.DevOpsAgentConnectionStatus"
    ]
    """<p>The DevOps Agent connection status for the service. Valid values:</p> <ul> <li> <p>CONNECTING - The service is being connected to the Agent Space.</p> </li> <li> <p>CONNECTED - The service is connected to the Agent Space.</p> </li> <li> <p>DISCONNECTED - The service is not connected to an Agent Space.</p> </li> <li> <p>FAILED - The connection attempt failed.</p> </li> </ul>"""
    dev_ops_agent_space_arn: NotRequired[
        "capo_resiliencehubv2.types.dev_ops_agent_space_arn.DevOpsAgentSpaceArn"
    ]
    """<p>The ARN of the DevOps Agent Agent Space linked to the service, when the service is linked to one.</p>"""
    open_findings_count: NotRequired["int"]
    """<p>The number of open findings.</p>"""
    resolved_findings_count: NotRequired["int"]
    """<p>The number of resolved findings.</p>"""
    dependency_discovery: NotRequired[
        "capo_resiliencehubv2.types.dependency_discovery_config.DependencyDiscoveryConfig"
    ]
    """<p>The dependency discovery configuration.</p>"""
    achievability: NotRequired["capo_resiliencehubv2.types.achievability.Achievability"]
    """<p>The achievability status of the service's resilience targets.</p>"""
    organization_id: NotRequired[
        "capo_resiliencehubv2.types.organization_id.OrganizationId"
    ]
    """<p>Displayed only if caller has access.</p>"""
    ou_id: NotRequired["capo_resiliencehubv2.types.ou_id.OuId"]
    """<p>Displayed only if caller has access.</p>"""
    account_id: NotRequired["capo_resiliencehubv2.types.account_id.AccountId"]
    """<p>Displayed only if caller has access.</p>"""
    resilience_score: NotRequired[
        "capo_resiliencehubv2.types.resilience_score_summary.ResilienceScoreSummary"
    ]
    """<p>The resilience score of the service, without its signals.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the service was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the service was last updated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ServiceSummary) -> dict:
    out: dict = {}
    out["serviceArn"] = value["service_arn"]
    out["name"] = value["name"]
    if "associated_systems" in value:
        import capo_resiliencehubv2.types.associated_system_list

        out["associatedSystems"] = (
            capo_resiliencehubv2.types.associated_system_list.serialize_json(
                value["associated_systems"]
            )
        )
    if "regions" in value:
        import capo_resiliencehubv2.types.region_list

        out["regions"] = capo_resiliencehubv2.types.region_list.serialize_json(
            value["regions"]
        )
    if "policy_arn" in value:
        out["policyArn"] = value["policy_arn"]
    if "assessment_status" in value:
        import capo_resiliencehubv2.types.assessment_status

        out["assessmentStatus"] = (
            capo_resiliencehubv2.types.assessment_status.serialize_json(
                value["assessment_status"]
            )
        )
    if "dev_ops_agent_status" in value:
        import capo_resiliencehubv2.types.dev_ops_agent_connection_status

        out["devOpsAgentStatus"] = (
            capo_resiliencehubv2.types.dev_ops_agent_connection_status.serialize_json(
                value["dev_ops_agent_status"]
            )
        )
    if "dev_ops_agent_space_arn" in value:
        out["devOpsAgentSpaceArn"] = value["dev_ops_agent_space_arn"]
    if "open_findings_count" in value:
        out["openFindingsCount"] = value["open_findings_count"]
    if "resolved_findings_count" in value:
        out["resolvedFindingsCount"] = value["resolved_findings_count"]
    if "dependency_discovery" in value:
        import capo_resiliencehubv2.types.dependency_discovery_config

        out["dependencyDiscovery"] = (
            capo_resiliencehubv2.types.dependency_discovery_config.serialize_json(
                value["dependency_discovery"]
            )
        )
    if "achievability" in value:
        import capo_resiliencehubv2.types.achievability

        out["achievability"] = capo_resiliencehubv2.types.achievability.serialize_json(
            value["achievability"]
        )
    if "organization_id" in value:
        out["organizationId"] = value["organization_id"]
    if "ou_id" in value:
        out["ouId"] = value["ou_id"]
    if "account_id" in value:
        out["accountId"] = value["account_id"]
    if "resilience_score" in value:
        import capo_resiliencehubv2.types.resilience_score_summary

        out["resilienceScore"] = (
            capo_resiliencehubv2.types.resilience_score_summary.serialize_json(
                value["resilience_score"]
            )
        )
    if "created_at" in value:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["createdAt"] = capo_resiliencehubv2.types._prelude.timestamp.serialize_json(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["updatedAt"] = capo_resiliencehubv2.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> ServiceSummary:
    out: ServiceSummary = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    else:
        out["service_arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("associatedSystems") is not None:
        import capo_resiliencehubv2.types.associated_system_list

        out["associated_systems"] = (
            capo_resiliencehubv2.types.associated_system_list.deserialize_json(
                data["associatedSystems"]
            )
        )
    if data.get("regions") is not None:
        import capo_resiliencehubv2.types.region_list

        out["regions"] = capo_resiliencehubv2.types.region_list.deserialize_json(
            data["regions"]
        )
    if data.get("policyArn") is not None:
        out["policy_arn"] = data["policyArn"]
    if data.get("assessmentStatus") is not None:
        import capo_resiliencehubv2.types.assessment_status

        out["assessment_status"] = (
            capo_resiliencehubv2.types.assessment_status.deserialize_json(
                data["assessmentStatus"]
            )
        )
    if data.get("devOpsAgentStatus") is not None:
        import capo_resiliencehubv2.types.dev_ops_agent_connection_status

        out["dev_ops_agent_status"] = (
            capo_resiliencehubv2.types.dev_ops_agent_connection_status.deserialize_json(
                data["devOpsAgentStatus"]
            )
        )
    if data.get("devOpsAgentSpaceArn") is not None:
        out["dev_ops_agent_space_arn"] = data["devOpsAgentSpaceArn"]
    if data.get("openFindingsCount") is not None:
        out["open_findings_count"] = data["openFindingsCount"]
    if data.get("resolvedFindingsCount") is not None:
        out["resolved_findings_count"] = data["resolvedFindingsCount"]
    if data.get("dependencyDiscovery") is not None:
        import capo_resiliencehubv2.types.dependency_discovery_config

        out["dependency_discovery"] = (
            capo_resiliencehubv2.types.dependency_discovery_config.deserialize_json(
                data["dependencyDiscovery"]
            )
        )
    if data.get("achievability") is not None:
        import capo_resiliencehubv2.types.achievability

        out["achievability"] = (
            capo_resiliencehubv2.types.achievability.deserialize_json(
                data["achievability"]
            )
        )
    if data.get("organizationId") is not None:
        out["organization_id"] = data["organizationId"]
    if data.get("ouId") is not None:
        out["ou_id"] = data["ouId"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("resilienceScore") is not None:
        import capo_resiliencehubv2.types.resilience_score_summary

        out["resilience_score"] = (
            capo_resiliencehubv2.types.resilience_score_summary.deserialize_json(
                data["resilienceScore"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["created_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["updated_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
                data["updatedAt"]
            )
        )
    return out
