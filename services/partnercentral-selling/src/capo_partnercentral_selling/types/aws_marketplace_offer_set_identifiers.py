"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsMarketplaceOfferSetIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aws_marketplace_offer_set_identifier

AwsMarketplaceOfferSetIdentifiers: TypeAlias = list[
    "capo_partnercentral_selling.types.aws_marketplace_offer_set_identifier.AwsMarketplaceOfferSetIdentifier"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AwsMarketplaceOfferSetIdentifiers:
    return [item for item in data if item is not None]
