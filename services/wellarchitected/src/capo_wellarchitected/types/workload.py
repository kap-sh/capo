"""Generated from Smithy shape ``com.amazonaws.wellarchitected#Workload``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_wellarchitected.types.aws_account_id
    import capo_wellarchitected.types.is_review_owner_update_acknowledged
    import capo_wellarchitected.types.notes
    import capo_wellarchitected.types.risk_counts
    import capo_wellarchitected.types.share_invitation_id
    import capo_wellarchitected.types.tag_map
    import capo_wellarchitected.types.workload_account_ids
    import capo_wellarchitected.types.workload_applications
    import capo_wellarchitected.types.workload_architectural_design
    import capo_wellarchitected.types.workload_arn
    import capo_wellarchitected.types.workload_aws_regions
    import capo_wellarchitected.types.workload_description
    import capo_wellarchitected.types.workload_discovery_config
    import capo_wellarchitected.types.workload_environment
    import capo_wellarchitected.types.workload_id
    import capo_wellarchitected.types.workload_improvement_status
    import capo_wellarchitected.types.workload_industry
    import capo_wellarchitected.types.workload_industry_type
    import capo_wellarchitected.types.workload_jira_configuration_output
    import capo_wellarchitected.types.workload_lenses
    import capo_wellarchitected.types.workload_name
    import capo_wellarchitected.types.workload_non_aws_regions
    import capo_wellarchitected.types.workload_pillar_priorities
    import capo_wellarchitected.types.workload_profiles
    import capo_wellarchitected.types.workload_review_owner


class Workload(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    workload_arn: NotRequired["capo_wellarchitected.types.workload_arn.WorkloadArn"]
    workload_name: NotRequired["capo_wellarchitected.types.workload_name.WorkloadName"]
    description: NotRequired[
        "capo_wellarchitected.types.workload_description.WorkloadDescription"
    ]
    environment: NotRequired[
        "capo_wellarchitected.types.workload_environment.WorkloadEnvironment"
    ]
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the workload was last updated.</p>"""
    account_ids: NotRequired[
        "capo_wellarchitected.types.workload_account_ids.WorkloadAccountIds"
    ]
    aws_regions: NotRequired[
        "capo_wellarchitected.types.workload_aws_regions.WorkloadAwsRegions"
    ]
    non_aws_regions: NotRequired[
        "capo_wellarchitected.types.workload_non_aws_regions.WorkloadNonAwsRegions"
    ]
    architectural_design: NotRequired[
        "capo_wellarchitected.types.workload_architectural_design.WorkloadArchitecturalDesign"
    ]
    review_owner: NotRequired[
        "capo_wellarchitected.types.workload_review_owner.WorkloadReviewOwner"
    ]
    review_restriction_date: NotRequired["datetime.datetime"]
    """<p>The review restriction date for the workload.</p>"""
    is_review_owner_update_acknowledged: NotRequired[
        "capo_wellarchitected.types.is_review_owner_update_acknowledged.IsReviewOwnerUpdateAcknowledged"
    ]
    """<p>Flag indicating whether the workload owner has acknowledged that the <i>Review owner</i> field is required.</p> <p>If a <b>Review owner</b> is not added to the workload within 60 days of acknowledgement, access to the workload is restricted until an owner is added.</p>"""
    industry_type: NotRequired[
        "capo_wellarchitected.types.workload_industry_type.WorkloadIndustryType"
    ]
    industry: NotRequired[
        "capo_wellarchitected.types.workload_industry.WorkloadIndustry"
    ]
    notes: NotRequired["capo_wellarchitected.types.notes.Notes"]
    improvement_status: NotRequired[
        "capo_wellarchitected.types.workload_improvement_status.WorkloadImprovementStatus"
    ]
    risk_counts: NotRequired["capo_wellarchitected.types.risk_counts.RiskCounts"]
    pillar_priorities: NotRequired[
        "capo_wellarchitected.types.workload_pillar_priorities.WorkloadPillarPriorities"
    ]
    lenses: NotRequired["capo_wellarchitected.types.workload_lenses.WorkloadLenses"]
    owner: NotRequired["capo_wellarchitected.types.aws_account_id.AwsAccountId"]
    share_invitation_id: NotRequired[
        "capo_wellarchitected.types.share_invitation_id.ShareInvitationId"
    ]
    """<p>The ID assigned to the share invitation.</p>"""
    tags: NotRequired["capo_wellarchitected.types.tag_map.TagMap"]
    """<p>The tags associated with the workload.</p>"""
    discovery_config: NotRequired[
        "capo_wellarchitected.types.workload_discovery_config.WorkloadDiscoveryConfig"
    ]
    """<p>Discovery configuration associated to the workload.</p>"""
    applications: NotRequired[
        "capo_wellarchitected.types.workload_applications.WorkloadApplications"
    ]
    """<p>List of AppRegistry application ARNs associated to the workload.</p>"""
    profiles: NotRequired[
        "capo_wellarchitected.types.workload_profiles.WorkloadProfiles"
    ]
    """<p>Profile associated with a workload.</p>"""
    prioritized_risk_counts: NotRequired[
        "capo_wellarchitected.types.risk_counts.RiskCounts"
    ]
    jira_configuration: NotRequired[
        "capo_wellarchitected.types.workload_jira_configuration_output.WorkloadJiraConfigurationOutput"
    ]
    """<p>Jira configuration for a specific workload.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Workload:
    out: Workload = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("WorkloadArn") is not None:
        out["workload_arn"] = data["WorkloadArn"]
    if data.get("WorkloadName") is not None:
        out["workload_name"] = data["WorkloadName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Environment") is not None:
        import capo_wellarchitected.types.workload_environment

        out["environment"] = (
            capo_wellarchitected.types.workload_environment._deserialize_json(
                data["Environment"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["updated_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    if data.get("AccountIds") is not None:
        import capo_wellarchitected.types.workload_account_ids

        out["account_ids"] = (
            capo_wellarchitected.types.workload_account_ids._deserialize_json(
                data["AccountIds"]
            )
        )
    if data.get("AwsRegions") is not None:
        import capo_wellarchitected.types.workload_aws_regions

        out["aws_regions"] = (
            capo_wellarchitected.types.workload_aws_regions._deserialize_json(
                data["AwsRegions"]
            )
        )
    if data.get("NonAwsRegions") is not None:
        import capo_wellarchitected.types.workload_non_aws_regions

        out["non_aws_regions"] = (
            capo_wellarchitected.types.workload_non_aws_regions._deserialize_json(
                data["NonAwsRegions"]
            )
        )
    if data.get("ArchitecturalDesign") is not None:
        out["architectural_design"] = data["ArchitecturalDesign"]
    if data.get("ReviewOwner") is not None:
        out["review_owner"] = data["ReviewOwner"]
    if data.get("ReviewRestrictionDate") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["review_restriction_date"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["ReviewRestrictionDate"]
            )
        )
    if data.get("IsReviewOwnerUpdateAcknowledged") is not None:
        out["is_review_owner_update_acknowledged"] = data[
            "IsReviewOwnerUpdateAcknowledged"
        ]
    if data.get("IndustryType") is not None:
        out["industry_type"] = data["IndustryType"]
    if data.get("Industry") is not None:
        out["industry"] = data["Industry"]
    if data.get("Notes") is not None:
        out["notes"] = data["Notes"]
    if data.get("ImprovementStatus") is not None:
        import capo_wellarchitected.types.workload_improvement_status

        out["improvement_status"] = (
            capo_wellarchitected.types.workload_improvement_status._deserialize_json(
                data["ImprovementStatus"]
            )
        )
    if data.get("RiskCounts") is not None:
        import capo_wellarchitected.types.risk_counts

        out["risk_counts"] = capo_wellarchitected.types.risk_counts._deserialize_json(
            data["RiskCounts"]
        )
    if data.get("PillarPriorities") is not None:
        import capo_wellarchitected.types.workload_pillar_priorities

        out["pillar_priorities"] = (
            capo_wellarchitected.types.workload_pillar_priorities._deserialize_json(
                data["PillarPriorities"]
            )
        )
    if data.get("Lenses") is not None:
        import capo_wellarchitected.types.workload_lenses

        out["lenses"] = capo_wellarchitected.types.workload_lenses._deserialize_json(
            data["Lenses"]
        )
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("ShareInvitationId") is not None:
        out["share_invitation_id"] = data["ShareInvitationId"]
    if data.get("Tags") is not None:
        import capo_wellarchitected.types.tag_map

        out["tags"] = capo_wellarchitected.types.tag_map._deserialize_json(data["Tags"])
    if data.get("DiscoveryConfig") is not None:
        import capo_wellarchitected.types.workload_discovery_config

        out["discovery_config"] = (
            capo_wellarchitected.types.workload_discovery_config._deserialize_json(
                data["DiscoveryConfig"]
            )
        )
    if data.get("Applications") is not None:
        import capo_wellarchitected.types.workload_applications

        out["applications"] = (
            capo_wellarchitected.types.workload_applications._deserialize_json(
                data["Applications"]
            )
        )
    if data.get("Profiles") is not None:
        import capo_wellarchitected.types.workload_profiles

        out["profiles"] = (
            capo_wellarchitected.types.workload_profiles._deserialize_json(
                data["Profiles"]
            )
        )
    if data.get("PrioritizedRiskCounts") is not None:
        import capo_wellarchitected.types.risk_counts

        out["prioritized_risk_counts"] = (
            capo_wellarchitected.types.risk_counts._deserialize_json(
                data["PrioritizedRiskCounts"]
            )
        )
    if data.get("JiraConfiguration") is not None:
        import capo_wellarchitected.types.workload_jira_configuration_output

        out["jira_configuration"] = (
            capo_wellarchitected.types.workload_jira_configuration_output._deserialize_json(
                data["JiraConfiguration"]
            )
        )
    return out
