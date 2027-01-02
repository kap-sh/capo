"""Generated from Smithy shape ``com.amazonaws.ecrpublic#MarketplaceProductIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.marketplace_product_id

MarketplaceProductIdList: TypeAlias = list[
    "capo_ecr_public.types.marketplace_product_id.MarketplaceProductId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MarketplaceProductIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> MarketplaceProductIdList:
    return [item for item in data if item is not None]
