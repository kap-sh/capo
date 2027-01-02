"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsMarketplaceProductIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aws_marketplace_product_arn

AwsMarketplaceProductIdentifiers: TypeAlias = list[
    "capo_partnercentral_selling.types.aws_marketplace_product_arn.AwsMarketplaceProductArn"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AwsMarketplaceProductIdentifiers:
    return [item for item in data if item is not None]
