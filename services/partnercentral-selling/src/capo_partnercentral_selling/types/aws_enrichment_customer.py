"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsEnrichmentCustomer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.eligible_program_list


class AwsEnrichmentCustomer(TypedDict, closed=True):
    account_name: NotRequired["str"]
    """<p>The name of the customer, as recorded by AWS.</p>"""
    industry: NotRequired["str"]
    """<p>The industry of the customer, as classified by AWS.</p>"""
    sub_industry: NotRequired["str"]
    """<p>The sub-industry of the customer, as classified by AWS.</p>"""
    sector: NotRequired["str"]
    """<p>The sector of the customer, as classified by AWS.</p>"""
    segment: NotRequired["str"]
    """<p>The market segment of the customer, as classified by AWS.</p>"""
    company_size: NotRequired["str"]
    """<p>The size of the customer company.</p>"""
    region: NotRequired["str"]
    """<p>The region of the customer, as classified by AWS.</p>"""
    sub_region: NotRequired["str"]
    """<p>The sub-region of the customer, as classified by AWS.</p>"""
    geo: NotRequired["str"]
    """<p>The geographic area of the customer, as classified by AWS.</p>"""
    country: NotRequired["str"]
    """<p>The country of the customer.</p>"""
    customer_account_planning_qualification: NotRequired["str"]
    """<p>Indicates whether the customer qualifies for account planning with AWS.</p>"""
    eligible_programs: NotRequired[
        "capo_partnercentral_selling.types.eligible_program_list.EligibleProgramList"
    ]
    """<p>The AWS programs that the customer is eligible for.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AwsEnrichmentCustomer) -> dict:
    out: dict = {}
    if "account_name" in value:
        out["AccountName"] = value["account_name"]
    if "industry" in value:
        out["Industry"] = value["industry"]
    if "sub_industry" in value:
        out["SubIndustry"] = value["sub_industry"]
    if "sector" in value:
        out["Sector"] = value["sector"]
    if "segment" in value:
        out["Segment"] = value["segment"]
    if "company_size" in value:
        out["CompanySize"] = value["company_size"]
    if "region" in value:
        out["Region"] = value["region"]
    if "sub_region" in value:
        out["SubRegion"] = value["sub_region"]
    if "geo" in value:
        out["Geo"] = value["geo"]
    if "country" in value:
        out["Country"] = value["country"]
    if "customer_account_planning_qualification" in value:
        out["CustomerAccountPlanningQualification"] = value[
            "customer_account_planning_qualification"
        ]
    if "eligible_programs" in value:
        import capo_partnercentral_selling.types.eligible_program_list

        out["EligiblePrograms"] = (
            capo_partnercentral_selling.types.eligible_program_list.serialize_aws_json_1_0(
                value["eligible_programs"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> AwsEnrichmentCustomer:
    out: AwsEnrichmentCustomer = {}  # type: ignore[typeddict-item]
    if data.get("AccountName") is not None:
        out["account_name"] = data["AccountName"]
    if data.get("Industry") is not None:
        out["industry"] = data["Industry"]
    if data.get("SubIndustry") is not None:
        out["sub_industry"] = data["SubIndustry"]
    if data.get("Sector") is not None:
        out["sector"] = data["Sector"]
    if data.get("Segment") is not None:
        out["segment"] = data["Segment"]
    if data.get("CompanySize") is not None:
        out["company_size"] = data["CompanySize"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("SubRegion") is not None:
        out["sub_region"] = data["SubRegion"]
    if data.get("Geo") is not None:
        out["geo"] = data["Geo"]
    if data.get("Country") is not None:
        out["country"] = data["Country"]
    if data.get("CustomerAccountPlanningQualification") is not None:
        out["customer_account_planning_qualification"] = data[
            "CustomerAccountPlanningQualification"
        ]
    if data.get("EligiblePrograms") is not None:
        import capo_partnercentral_selling.types.eligible_program_list

        out["eligible_programs"] = (
            capo_partnercentral_selling.types.eligible_program_list.deserialize_aws_json_1_0(
                data["EligiblePrograms"]
            )
        )
    return out
