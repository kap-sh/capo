"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#RelatedEntityType``."""

from typing import Literal, TypeAlias, cast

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
def serialize_aws_json_1_0(value: RelatedEntityType) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> RelatedEntityType:
    return cast(RelatedEntityType, data)
