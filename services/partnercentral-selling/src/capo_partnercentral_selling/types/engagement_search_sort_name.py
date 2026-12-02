"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementSearchSortName``."""

from typing import Literal, TypeAlias, cast

"""<p>The engagement fields that you can sort on in <code>SearchEngagements</code>. Text and score fields sort in lexical (string) order.</p>"""
EngagementSearchSortName: TypeAlias = Literal[
    "EngagementId",
    "Title",
    "PartnerId",
    "CreatedAt",
    "LastModifiedAt",
    "MemberCount",
    "ProspectingCustomerGeo",
    "ProspectingCustomerRegion",
    "ProspectingCustomerIndustry",
    "ProspectingCustomerSegment",
    "ProspectingCustomerCountry",
    "ProspectingCustomerCompanySize",
    "ProspectingInsightsMarketplaceEngagementScore",
    "ProspectingInsightsSolutionCategory",
    "ProspectingInsightsSolutionSubCategory",
    "LeadQualificationStatus",
    "LeadReadinessScore",
    "LeadCustomerIndustry",
    "LeadCustomerCountryCode",
    "LeadCustomerAwsMaturity",
    "LeadCustomerMarketSegment",
    "LeadCustomerCompanyName",
    "LeadInteractionsContactFirstName",
    "LeadInteractionsContactLastName",
    "LeadInteractionsUsecase",
    "LeadInteractionsContactBusinessTitle",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EngagementSearchSortName) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> EngagementSearchSortName:
    return cast(EngagementSearchSortName, data)
