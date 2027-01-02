"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#RelatedEntityType``."""

from typing import Literal, TypeAlias

"""<p>The type of an entity that you associate with an opportunity. Valid values are <code>Solutions</code>, <code>AwsProducts</code>, <code>AwsMarketplaceOffers</code>, <code>AwsMarketplaceOfferSets</code>, <code>AwsMarketplaceSolutions</code>, and <code>AwsMarketplaceProducts</code>.</p>"""
RelatedEntityType: TypeAlias = Literal[
    "Solutions",
    "AwsProducts",
    "AwsMarketplaceOffers",
    "AwsMarketplaceOfferSets",
    "AwsMarketplaceSolutions",
    "AwsMarketplaceProducts",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RelatedEntityType) -> str:
    return value
