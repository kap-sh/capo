"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchSortName``."""

from typing import Literal, TypeAlias

"""<p>The name of an opportunity field that you can use to sort opportunity search results.</p>"""
OpportunitySearchSortName: TypeAlias = Literal[
    "OpportunityId",
    "Stage",
    "ReviewStatus",
    "CustomerCompanyName",
    "LastModifiedDate",
    "TargetCloseDate",
    "CreatedDate",
    "CountryCode",
    "PartnerProjectTitle",
    "OpportunityType",
    "PartnerOpportunityIdentifier",
    "Industry",
    "AwsAccountId",
    "Origin",
    "NextStep",
    "CosellMotion",
    "OpportunityOwner",
    "EngagementScore",
    "EstimatedMrr",
    "Tags",
    "OfferId",
    "OfferSetId",
    "ApnPrograms",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OpportunitySearchSortName) -> str:
    return value
