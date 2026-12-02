"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementSearchFilterName``."""

from typing import Literal, TypeAlias, cast

"""<p>The engagement fields that you can filter on in <code>SearchEngagements</code>.</p>"""
EngagementSearchFilterName: TypeAlias = Literal[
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
    "LeadInteractionsSourceType",
    "LeadCustomerCompanyName",
    "LeadInteractionsContactFirstName",
    "LeadInteractionsContactLastName",
    "LeadInteractionsUsecase",
    "LeadInteractionsSourceName",
    "LeadInteractionsContactBusinessTitle",
    "ContextType",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EngagementSearchFilterName) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> EngagementSearchFilterName:
    return cast(EngagementSearchFilterName, data)
