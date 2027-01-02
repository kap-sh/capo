"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#RegionalPriceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.regional_price

RegionalPriceList: TypeAlias = list[
    "capo_marketplace_agreement.types.regional_price.RegionalPrice"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RegionalPriceList:
    import capo_marketplace_agreement.types.regional_price

    out: RegionalPriceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.regional_price._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RegionalPriceList:
    import capo_marketplace_agreement.types.regional_price

    out: RegionalPriceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.regional_price._deserialize_cbor(item)
        )
    return out
