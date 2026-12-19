"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#DiscountRule``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_marketplace_agreement.errors import DeserializationError

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.dimension_discount_list
    import capo_marketplace_agreement.types.discount_applies_to
    import capo_marketplace_agreement.types.price_protection


class DiscountRule(TypedDict, closed=True):
    applies_to: "capo_marketplace_agreement.types.discount_applies_to.DiscountAppliesTo"
    """<p>The products that the discount rule applies to.</p>"""
    dimension_discounts: (
        "capo_marketplace_agreement.types.dimension_discount_list.DimensionDiscountList"
    )
    """<p>The discount percentage for each dimension that the rule covers.</p>"""
    price_protection: (
        "capo_marketplace_agreement.types.price_protection.PriceProtection"
    )
    """<p>Whether price protection applies to the rule. Price protection covers whole products rather than only the discounted dimensions. When <code>Enabled</code>, the base-offer price at acceptance becomes the maximum price for every dimension that the base offer prices at acceptance, including dimensions that no rule discounts. A later price increase doesn't apply to those dimensions, and a later price decrease does.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DiscountRule) -> dict:
    out: dict = {}
    import capo_marketplace_agreement.types.discount_applies_to

    out["appliesTo"] = (
        capo_marketplace_agreement.types.discount_applies_to.serialize_aws_json_1_0(
            value["applies_to"]
        )
    )
    import capo_marketplace_agreement.types.dimension_discount_list

    out["dimensionDiscounts"] = (
        capo_marketplace_agreement.types.dimension_discount_list.serialize_aws_json_1_0(
            value["dimension_discounts"]
        )
    )
    import capo_marketplace_agreement.types.price_protection

    out["priceProtection"] = (
        capo_marketplace_agreement.types.price_protection.serialize_aws_json_1_0(
            value["price_protection"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> DiscountRule:
    out: DiscountRule = {}  # type: ignore[typeddict-item]
    if data.get("appliesTo") is not None:
        import capo_marketplace_agreement.types.discount_applies_to

        out["applies_to"] = (
            capo_marketplace_agreement.types.discount_applies_to.deserialize_aws_json_1_0(
                data["appliesTo"]
            )
        )
    else:
        raise DeserializationError("DiscountRule.applies_to required")
    if data.get("dimensionDiscounts") is not None:
        import capo_marketplace_agreement.types.dimension_discount_list

        out["dimension_discounts"] = (
            capo_marketplace_agreement.types.dimension_discount_list.deserialize_aws_json_1_0(
                data["dimensionDiscounts"]
            )
        )
    else:
        out["dimension_discounts"] = []
    if data.get("priceProtection") is not None:
        import capo_marketplace_agreement.types.price_protection

        out["price_protection"] = (
            capo_marketplace_agreement.types.price_protection.deserialize_aws_json_1_0(
                data["priceProtection"]
            )
        )
    else:
        import typing

        out["price_protection"] = typing.cast(
            "capo_marketplace_agreement.types.price_protection.PriceProtection", ""
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DiscountRule) -> dict:
    out: dict = {}
    import capo_marketplace_agreement.types.discount_applies_to

    out["appliesTo"] = (
        capo_marketplace_agreement.types.discount_applies_to.serialize_cbor(
            value["applies_to"]
        )
    )
    import capo_marketplace_agreement.types.dimension_discount_list

    out["dimensionDiscounts"] = (
        capo_marketplace_agreement.types.dimension_discount_list.serialize_cbor(
            value["dimension_discounts"]
        )
    )
    import capo_marketplace_agreement.types.price_protection

    out["priceProtection"] = (
        capo_marketplace_agreement.types.price_protection.serialize_cbor(
            value["price_protection"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> DiscountRule:
    out: DiscountRule = {}  # type: ignore[typeddict-item]
    if data.get("appliesTo") is not None:
        import capo_marketplace_agreement.types.discount_applies_to

        out["applies_to"] = (
            capo_marketplace_agreement.types.discount_applies_to.deserialize_cbor(
                data["appliesTo"]
            )
        )
    else:
        raise DeserializationError("DiscountRule.applies_to required")
    if data.get("dimensionDiscounts") is not None:
        import capo_marketplace_agreement.types.dimension_discount_list

        out["dimension_discounts"] = (
            capo_marketplace_agreement.types.dimension_discount_list.deserialize_cbor(
                data["dimensionDiscounts"]
            )
        )
    else:
        out["dimension_discounts"] = []
    if data.get("priceProtection") is not None:
        import capo_marketplace_agreement.types.price_protection

        out["price_protection"] = (
            capo_marketplace_agreement.types.price_protection.deserialize_cbor(
                data["priceProtection"]
            )
        )
    else:
        import typing

        out["price_protection"] = typing.cast(
            "capo_marketplace_agreement.types.price_protection.PriceProtection", ""
        )
    return out
