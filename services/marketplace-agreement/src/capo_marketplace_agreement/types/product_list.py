"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#ProductList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.discount_product

ProductList: TypeAlias = list[
    "capo_marketplace_agreement.types.discount_product.DiscountProduct"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ProductList) -> list:
    import capo_marketplace_agreement.types.discount_product

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_agreement.types.discount_product.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> ProductList:
    import capo_marketplace_agreement.types.discount_product

    out: ProductList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.discount_product.deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProductList) -> list:
    import capo_marketplace_agreement.types.discount_product

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_agreement.types.discount_product.serialize_cbor(item)
        )
    return out


def deserialize_cbor(data: list) -> ProductList:
    import capo_marketplace_agreement.types.discount_product

    out: ProductList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.discount_product.deserialize_cbor(item)
        )
    return out
