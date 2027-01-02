"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#DimensionDiscountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.dimension_discount

DimensionDiscountList: TypeAlias = list[
    "capo_marketplace_agreement.types.dimension_discount.DimensionDiscount"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DimensionDiscountList:
    import capo_marketplace_agreement.types.dimension_discount

    out: DimensionDiscountList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.dimension_discount._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DimensionDiscountList:
    import capo_marketplace_agreement.types.dimension_discount

    out: DimensionDiscountList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.dimension_discount._deserialize_cbor(item)
        )
    return out
