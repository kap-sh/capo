"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsOpportunitySummaryFullView``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aws_opportunity_customer
    import capo_partnercentral_selling.types.aws_opportunity_insights
    import capo_partnercentral_selling.types.aws_opportunity_life_cycle
    import capo_partnercentral_selling.types.aws_opportunity_project
    import capo_partnercentral_selling.types.aws_opportunity_related_entities
    import capo_partnercentral_selling.types.aws_opportunity_team_members_list
    import capo_partnercentral_selling.types.aws_software_revenue
    import capo_partnercentral_selling.types.involvement_type_change_reason
    import capo_partnercentral_selling.types.opportunity_identifier
    import capo_partnercentral_selling.types.opportunity_origin
    import capo_partnercentral_selling.types.sales_involvement_type
    import capo_partnercentral_selling.types.visibility


class AwsOpportunitySummaryFullView(TypedDict, closed=True):
    related_opportunity_id: NotRequired[
        "capo_partnercentral_selling.types.opportunity_identifier.OpportunityIdentifier"
    ]
    """<p>Identifier of the related partner opportunity.</p>"""
    origin: NotRequired[
        "capo_partnercentral_selling.types.opportunity_origin.OpportunityOrigin"
    ]
    """<p>Source origin of the AWS opportunity.</p>"""
    involvement_type: NotRequired[
        "capo_partnercentral_selling.types.sales_involvement_type.SalesInvolvementType"
    ]
    """<p>Type of AWS involvement in the opportunity.</p>"""
    visibility: NotRequired["capo_partnercentral_selling.types.visibility.Visibility"]
    """<p>Visibility level for the AWS opportunity.</p>"""
    life_cycle: NotRequired[
        "capo_partnercentral_selling.types.aws_opportunity_life_cycle.AwsOpportunityLifeCycle"
    ]
    """<p>Contains lifecycle details of the AWS opportunity, such as its stage, review status, and target close date.</p>"""
    opportunity_team: NotRequired[
        "capo_partnercentral_selling.types.aws_opportunity_team_members_list.AwsOpportunityTeamMembersList"
    ]
    """<p>AWS team members involved in the opportunity.</p>"""
    insights: NotRequired[
        "capo_partnercentral_selling.types.aws_opportunity_insights.AwsOpportunityInsights"
    ]
    """<p>Contains the insights that AWS provides for the opportunity, such as the engagement score and the recommended next actions.</p>"""
    involvement_type_change_reason: NotRequired[
        "capo_partnercentral_selling.types.involvement_type_change_reason.InvolvementTypeChangeReason"
    ]
    """<p>Reason for changes in AWS involvement type for the opportunity.</p>"""
    related_entity_ids: NotRequired[
        "capo_partnercentral_selling.types.aws_opportunity_related_entities.AwsOpportunityRelatedEntities"
    ]
    """<p>Lists the identifiers of entities that relate to the AWS opportunity, such as AWS products and partner solutions.</p>"""
    customer: NotRequired[
        "capo_partnercentral_selling.types.aws_opportunity_customer.AwsOpportunityCustomer"
    ]
    """<p>Contains details about the customer that the AWS opportunity belongs to.</p>"""
    project: NotRequired[
        "capo_partnercentral_selling.types.aws_opportunity_project.AwsOpportunityProject"
    ]
    """<p>Contains details about the project that the AWS opportunity covers.</p>"""
    cosell_motion: NotRequired["str"]
    """<p>Engagement classification for this opportunity. Read-only. Null before scoring. Known values: <code>AWS Field-engaged</code>, <code>Agent-engaged</code>, <code>Partner-led</code>.</p>"""
    cosell_motion_reason: NotRequired["str"]
    """<p>The plain-language reason for the current <code>CosellMotion</code> value. Read-only. Null when <code>CosellMotion</code> is null.</p>"""
    software_revenue: NotRequired[
        "capo_partnercentral_selling.types.aws_software_revenue.AwsSoftwareRevenue"
    ]
    """<p>Seller-provided PARC deal terms: commitment value, discount, and contract dates.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AwsOpportunitySummaryFullView:
    out: AwsOpportunitySummaryFullView = {}  # type: ignore[typeddict-item]
    if data.get("RelatedOpportunityId") is not None:
        out["related_opportunity_id"] = data["RelatedOpportunityId"]
    if data.get("Origin") is not None:
        import capo_partnercentral_selling.types.opportunity_origin

        out["origin"] = (
            capo_partnercentral_selling.types.opportunity_origin._deserialize_aws_json_1_0(
                data["Origin"]
            )
        )
    if data.get("InvolvementType") is not None:
        import capo_partnercentral_selling.types.sales_involvement_type

        out["involvement_type"] = (
            capo_partnercentral_selling.types.sales_involvement_type._deserialize_aws_json_1_0(
                data["InvolvementType"]
            )
        )
    if data.get("Visibility") is not None:
        import capo_partnercentral_selling.types.visibility

        out["visibility"] = (
            capo_partnercentral_selling.types.visibility._deserialize_aws_json_1_0(
                data["Visibility"]
            )
        )
    if data.get("LifeCycle") is not None:
        import capo_partnercentral_selling.types.aws_opportunity_life_cycle

        out["life_cycle"] = (
            capo_partnercentral_selling.types.aws_opportunity_life_cycle._deserialize_aws_json_1_0(
                data["LifeCycle"]
            )
        )
    if data.get("OpportunityTeam") is not None:
        import capo_partnercentral_selling.types.aws_opportunity_team_members_list

        out["opportunity_team"] = (
            capo_partnercentral_selling.types.aws_opportunity_team_members_list._deserialize_aws_json_1_0(
                data["OpportunityTeam"]
            )
        )
    if data.get("Insights") is not None:
        import capo_partnercentral_selling.types.aws_opportunity_insights

        out["insights"] = (
            capo_partnercentral_selling.types.aws_opportunity_insights._deserialize_aws_json_1_0(
                data["Insights"]
            )
        )
    if data.get("InvolvementTypeChangeReason") is not None:
        import capo_partnercentral_selling.types.involvement_type_change_reason

        out["involvement_type_change_reason"] = (
            capo_partnercentral_selling.types.involvement_type_change_reason._deserialize_aws_json_1_0(
                data["InvolvementTypeChangeReason"]
            )
        )
    if data.get("RelatedEntityIds") is not None:
        import capo_partnercentral_selling.types.aws_opportunity_related_entities

        out["related_entity_ids"] = (
            capo_partnercentral_selling.types.aws_opportunity_related_entities._deserialize_aws_json_1_0(
                data["RelatedEntityIds"]
            )
        )
    if data.get("Customer") is not None:
        import capo_partnercentral_selling.types.aws_opportunity_customer

        out["customer"] = (
            capo_partnercentral_selling.types.aws_opportunity_customer._deserialize_aws_json_1_0(
                data["Customer"]
            )
        )
    if data.get("Project") is not None:
        import capo_partnercentral_selling.types.aws_opportunity_project

        out["project"] = (
            capo_partnercentral_selling.types.aws_opportunity_project._deserialize_aws_json_1_0(
                data["Project"]
            )
        )
    if data.get("CosellMotion") is not None:
        out["cosell_motion"] = data["CosellMotion"]
    if data.get("CosellMotionReason") is not None:
        out["cosell_motion_reason"] = data["CosellMotionReason"]
    if data.get("SoftwareRevenue") is not None:
        import capo_partnercentral_selling.types.aws_software_revenue

        out["software_revenue"] = (
            capo_partnercentral_selling.types.aws_software_revenue._deserialize_aws_json_1_0(
                data["SoftwareRevenue"]
            )
        )
    return out


def _redact_sensitive(value: AwsOpportunitySummaryFullView) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "life_cycle" in value:
        import capo_partnercentral_selling.types.aws_opportunity_life_cycle

        out["life_cycle"] = (
            capo_partnercentral_selling.types.aws_opportunity_life_cycle._redact_sensitive(
                value["life_cycle"]
            )
        )
    if "opportunity_team" in value:
        import capo_partnercentral_selling.types.aws_opportunity_team_members_list

        out["opportunity_team"] = (
            capo_partnercentral_selling.types.aws_opportunity_team_members_list._redact_sensitive(
                value["opportunity_team"]
            )
        )
    if "insights" in value:
        import capo_partnercentral_selling.types.aws_opportunity_insights

        out["insights"] = (
            capo_partnercentral_selling.types.aws_opportunity_insights._redact_sensitive(
                value["insights"]
            )
        )
    if "customer" in value:
        import capo_partnercentral_selling.types.aws_opportunity_customer

        out["customer"] = (
            capo_partnercentral_selling.types.aws_opportunity_customer._redact_sensitive(
                value["customer"]
            )
        )
    if "project" in value:
        import capo_partnercentral_selling.types.aws_opportunity_project

        out["project"] = (
            capo_partnercentral_selling.types.aws_opportunity_project._redact_sensitive(
                value["project"]
            )
        )
    if "software_revenue" in value:
        import capo_partnercentral_selling.types.aws_software_revenue

        out["software_revenue"] = (
            capo_partnercentral_selling.types.aws_software_revenue._redact_sensitive(
                value["software_revenue"]
            )
        )
    return out
