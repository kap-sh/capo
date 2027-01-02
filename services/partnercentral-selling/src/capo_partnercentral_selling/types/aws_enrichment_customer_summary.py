"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsEnrichmentCustomerSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.eligible_program_list
    import capo_partnercentral_selling.types.enrichment_value


class AwsEnrichmentCustomerSummary(TypedDict, closed=True):
    industry: NotRequired["str"]
    """<p>The industry of the customer, as classified by AWS.</p>"""
    account_planning_qualification: NotRequired[
        "capo_partnercentral_selling.types.enrichment_value.EnrichmentValue"
    ]
    """<p>Indicates whether the customer qualifies for account planning with AWS.</p>"""
    eligible_programs: NotRequired[
        "capo_partnercentral_selling.types.eligible_program_list.EligibleProgramList"
    ]
    """<p>The AWS programs that the customer is eligible for.</p>"""
    geo: NotRequired["str"]
    """<p>The geographic area of the customer, as classified by AWS.</p>"""
    country: NotRequired["str"]
    """<p>The country of the customer.</p>"""
    segment: NotRequired["str"]
    """<p>The market segment of the customer, as classified by AWS.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AwsEnrichmentCustomerSummary:
    out: AwsEnrichmentCustomerSummary = {}  # type: ignore[typeddict-item]
    if data.get("Industry") is not None:
        out["industry"] = data["Industry"]
    if data.get("AccountPlanningQualification") is not None:
        out["account_planning_qualification"] = data["AccountPlanningQualification"]
    if data.get("EligiblePrograms") is not None:
        import capo_partnercentral_selling.types.eligible_program_list

        out["eligible_programs"] = (
            capo_partnercentral_selling.types.eligible_program_list._deserialize_aws_json_1_0(
                data["EligiblePrograms"]
            )
        )
    if data.get("Geo") is not None:
        out["geo"] = data["Geo"]
    if data.get("Country") is not None:
        out["country"] = data["Country"]
    if data.get("Segment") is not None:
        out["segment"] = data["Segment"]
    return out
