"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#RegionalPriceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.regional_price

RegionalPriceList: TypeAlias = list[
    "capo_marketplace_agreement.types.regional_price.RegionalPrice"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: RegionalPriceList) -> list:
    import capo_marketplace_agreement.types.regional_price

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_agreement.types.regional_price.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> RegionalPriceList:
    import capo_marketplace_agreement.types.regional_price

    out: RegionalPriceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.regional_price.deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RegionalPriceList) -> list:
    import capo_marketplace_agreement.types.regional_price

    out: list = []
    for item in value:
        out.append(capo_marketplace_agreement.types.regional_price.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> RegionalPriceList:
    import capo_marketplace_agreement.types.regional_price

    out: RegionalPriceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.regional_price.deserialize_cbor(item)
        )
    return out
