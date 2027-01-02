"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.opportunity_identifier
    import capo_partnercentral_selling.types.opportunity_search_aws_summary
    import capo_partnercentral_selling.types.opportunity_search_customer
    import capo_partnercentral_selling.types.opportunity_search_life_cycle
    import capo_partnercentral_selling.types.opportunity_search_project
    import capo_partnercentral_selling.types.opportunity_search_related_entity_identifiers
    import capo_partnercentral_selling.types.opportunity_search_team_members_list
    import capo_partnercentral_selling.types.opportunity_type
    import capo_partnercentral_selling.types.tag_list


class OpportunitySearchSummary(TypedDict, closed=True):
    id: "capo_partnercentral_selling.types.opportunity_identifier.OpportunityIdentifier"
    """<p>The read-only, system-generated unique identifier of the opportunity.</p>"""
    last_modified_date: "capo_partnercentral_selling.types.date_time.DateTime"
    """<p>The date and time when the opportunity was last modified, in UTC.</p>"""
    created_date: "capo_partnercentral_selling.types.date_time.DateTime"
    """<p>The date and time when the opportunity was created, in UTC.</p>"""
    opportunity_type: NotRequired[
        "capo_partnercentral_selling.types.opportunity_type.OpportunityType"
    ]
    """<p>Specifies whether the opportunity is a new business opportunity, a renewal, or an expansion.</p>"""
    partner_opportunity_identifier: NotRequired["str"]
    """<p>The unique identifier of the opportunity in your customer relationship management (CRM) system. This value lets you link the opportunity to your CRM.</p>"""
    life_cycle: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_life_cycle.OpportunitySearchLifeCycle"
    ]
    """<p>A curated lifecycle view: review status, stage, next steps, and target close date.</p>"""
    customer: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_customer.OpportunitySearchCustomer"
    ]
    """<p>A curated customer view: company name, industry, AWS account, and country.</p>"""
    project: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_project.OpportunitySearchProject"
    ]
    """<p>A curated project view: title, AWS Partner Network (APN) programs, and expected customer spend.</p>"""
    tags: NotRequired["capo_partnercentral_selling.types.tag_list.TagList"]
    """<p>The tags associated with the opportunity, returned as key-value pairs.</p>"""
    related_entity_identifiers: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_related_entity_identifiers.OpportunitySearchRelatedEntityIdentifiers"
    ]
    """<p>Curated related-entity identifiers surfaced in search: AWS Marketplace offers, offer sets, and solutions.</p>"""
    opportunity_team: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_team_members_list.OpportunitySearchTeamMembersList"
    ]
    """<p>The opportunity owner and team members. Search results include only each member's name and business title, and exclude contact email and phone.</p>"""
    aws_opportunity_summary: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_aws_summary.OpportunitySearchAwsSummary"
    ]
    """<p>The AWS-side view of this opportunity. Absent when no AWS opportunity summary record exists yet.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> OpportunitySearchSummary:
    out: OpportunitySearchSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("LastModifiedDate") is not None:
        import capo_partnercentral_selling.types.date_time

        out["last_modified_date"] = (
            capo_partnercentral_selling.types.date_time._deserialize_aws_json_1_0(
                data["LastModifiedDate"]
            )
        )
    else:
        import datetime

        out["last_modified_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("CreatedDate") is not None:
        import capo_partnercentral_selling.types.date_time

        out["created_date"] = (
            capo_partnercentral_selling.types.date_time._deserialize_aws_json_1_0(
                data["CreatedDate"]
            )
        )
    else:
        import datetime

        out["created_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("OpportunityType") is not None:
        import capo_partnercentral_selling.types.opportunity_type

        out["opportunity_type"] = (
            capo_partnercentral_selling.types.opportunity_type._deserialize_aws_json_1_0(
                data["OpportunityType"]
            )
        )
    if data.get("PartnerOpportunityIdentifier") is not None:
        out["partner_opportunity_identifier"] = data["PartnerOpportunityIdentifier"]
    if data.get("LifeCycle") is not None:
        import capo_partnercentral_selling.types.opportunity_search_life_cycle

        out["life_cycle"] = (
            capo_partnercentral_selling.types.opportunity_search_life_cycle._deserialize_aws_json_1_0(
                data["LifeCycle"]
            )
        )
    if data.get("Customer") is not None:
        import capo_partnercentral_selling.types.opportunity_search_customer

        out["customer"] = (
            capo_partnercentral_selling.types.opportunity_search_customer._deserialize_aws_json_1_0(
                data["Customer"]
            )
        )
    if data.get("Project") is not None:
        import capo_partnercentral_selling.types.opportunity_search_project

        out["project"] = (
            capo_partnercentral_selling.types.opportunity_search_project._deserialize_aws_json_1_0(
                data["Project"]
            )
        )
    if data.get("Tags") is not None:
        import capo_partnercentral_selling.types.tag_list

        out["tags"] = (
            capo_partnercentral_selling.types.tag_list._deserialize_aws_json_1_0(
                data["Tags"]
            )
        )
    if data.get("RelatedEntityIdentifiers") is not None:
        import capo_partnercentral_selling.types.opportunity_search_related_entity_identifiers

        out["related_entity_identifiers"] = (
            capo_partnercentral_selling.types.opportunity_search_related_entity_identifiers._deserialize_aws_json_1_0(
                data["RelatedEntityIdentifiers"]
            )
        )
    if data.get("OpportunityTeam") is not None:
        import capo_partnercentral_selling.types.opportunity_search_team_members_list

        out["opportunity_team"] = (
            capo_partnercentral_selling.types.opportunity_search_team_members_list._deserialize_aws_json_1_0(
                data["OpportunityTeam"]
            )
        )
    if data.get("AwsOpportunitySummary") is not None:
        import capo_partnercentral_selling.types.opportunity_search_aws_summary

        out["aws_opportunity_summary"] = (
            capo_partnercentral_selling.types.opportunity_search_aws_summary._deserialize_aws_json_1_0(
                data["AwsOpportunitySummary"]
            )
        )
    return out


def _redact_sensitive(value: OpportunitySearchSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "life_cycle" in value:
        import capo_partnercentral_selling.types.opportunity_search_life_cycle

        out["life_cycle"] = (
            capo_partnercentral_selling.types.opportunity_search_life_cycle._redact_sensitive(
                value["life_cycle"]
            )
        )
    if "customer" in value:
        import capo_partnercentral_selling.types.opportunity_search_customer

        out["customer"] = (
            capo_partnercentral_selling.types.opportunity_search_customer._redact_sensitive(
                value["customer"]
            )
        )
    if "project" in value:
        import capo_partnercentral_selling.types.opportunity_search_project

        out["project"] = (
            capo_partnercentral_selling.types.opportunity_search_project._redact_sensitive(
                value["project"]
            )
        )
    if "opportunity_team" in value:
        import capo_partnercentral_selling.types.opportunity_search_team_members_list

        out["opportunity_team"] = (
            capo_partnercentral_selling.types.opportunity_search_team_members_list._redact_sensitive(
                value["opportunity_team"]
            )
        )
    if "aws_opportunity_summary" in value:
        import capo_partnercentral_selling.types.opportunity_search_aws_summary

        out["aws_opportunity_summary"] = (
            capo_partnercentral_selling.types.opportunity_search_aws_summary._redact_sensitive(
                value["aws_opportunity_summary"]
            )
        )
    return out
