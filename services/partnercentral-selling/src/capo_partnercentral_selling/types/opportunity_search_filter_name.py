"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchFilterName``."""

from typing import Literal, TypeAlias, cast

"""<p>The name of an opportunity field that an opportunity search condition can apply to.</p>"""
OpportunitySearchFilterName: TypeAlias = Literal[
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
    "ApnPrograms",
    "Origin",
    "Tags",
    "NextStep",
    "OfferId",
    "OfferSetId",
    "AwsMarketplaceSolution",
    "CosellMotion",
    "OpportunityOwner",
    "EstimatedMrr",
    "EngagementScore",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchFilterName) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> OpportunitySearchFilterName:
    return cast(OpportunitySearchFilterName, data)
