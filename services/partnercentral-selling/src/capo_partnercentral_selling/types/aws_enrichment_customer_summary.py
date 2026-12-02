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
def serialize_aws_json_1_0(value: AwsEnrichmentCustomerSummary) -> dict:
    out: dict = {}
    if "industry" in value:
        out["Industry"] = value["industry"]
    if "account_planning_qualification" in value:
        out["AccountPlanningQualification"] = value["account_planning_qualification"]
    if "eligible_programs" in value:
        import capo_partnercentral_selling.types.eligible_program_list

        out["EligiblePrograms"] = (
            capo_partnercentral_selling.types.eligible_program_list.serialize_aws_json_1_0(
                value["eligible_programs"]
            )
        )
    if "geo" in value:
        out["Geo"] = value["geo"]
    if "country" in value:
        out["Country"] = value["country"]
    if "segment" in value:
        out["Segment"] = value["segment"]
    return out


def deserialize_aws_json_1_0(data: dict) -> AwsEnrichmentCustomerSummary:
    out: AwsEnrichmentCustomerSummary = {}  # type: ignore[typeddict-item]
    if data.get("Industry") is not None:
        out["industry"] = data["Industry"]
    if data.get("AccountPlanningQualification") is not None:
        out["account_planning_qualification"] = data["AccountPlanningQualification"]
    if data.get("EligiblePrograms") is not None:
        import capo_partnercentral_selling.types.eligible_program_list

        out["eligible_programs"] = (
            capo_partnercentral_selling.types.eligible_program_list.deserialize_aws_json_1_0(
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
