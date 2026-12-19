"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#DiscountRule``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.dimension_discount_list
    import capo_marketplace_discovery.types.discount_applies_to
    import capo_marketplace_discovery.types.price_protection


class DiscountRule(TypedDict, closed=True):
    applies_to: "capo_marketplace_discovery.types.discount_applies_to.DiscountAppliesTo"
    """<p>The products that the discount rule applies to.</p>"""
    dimension_discounts: (
        "capo_marketplace_discovery.types.dimension_discount_list.DimensionDiscountList"
    )
    """<p>The discount percentage for each dimension that the rule covers.</p>"""
    price_protection: (
        "capo_marketplace_discovery.types.price_protection.PriceProtection"
    )
    """<p>Indicates whether price protection is enabled for this discount rule.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DiscountRule) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.discount_applies_to

    out["appliesTo"] = (
        capo_marketplace_discovery.types.discount_applies_to.serialize_json(
            value["applies_to"]
        )
    )
    import capo_marketplace_discovery.types.dimension_discount_list

    out["dimensionDiscounts"] = (
        capo_marketplace_discovery.types.dimension_discount_list.serialize_json(
            value["dimension_discounts"]
        )
    )
    import capo_marketplace_discovery.types.price_protection

    out["priceProtection"] = (
        capo_marketplace_discovery.types.price_protection.serialize_json(
            value["price_protection"]
        )
    )
    return out


def deserialize_json(data: dict) -> DiscountRule:
    out: DiscountRule = {}  # type: ignore[typeddict-item]
    if data.get("appliesTo") is not None:
        import capo_marketplace_discovery.types.discount_applies_to

        out["applies_to"] = (
            capo_marketplace_discovery.types.discount_applies_to.deserialize_json(
                data["appliesTo"]
            )
        )
    else:
        raise DeserializationError("DiscountRule.applies_to required")
    if data.get("dimensionDiscounts") is not None:
        import capo_marketplace_discovery.types.dimension_discount_list

        out["dimension_discounts"] = (
            capo_marketplace_discovery.types.dimension_discount_list.deserialize_json(
                data["dimensionDiscounts"]
            )
        )
    else:
        out["dimension_discounts"] = []
    if data.get("priceProtection") is not None:
        import capo_marketplace_discovery.types.price_protection

        out["price_protection"] = (
            capo_marketplace_discovery.types.price_protection.deserialize_json(
                data["priceProtection"]
            )
        )
    else:
        import typing

        out["price_protection"] = typing.cast(
            "capo_marketplace_discovery.types.price_protection.PriceProtection", ""
        )
    return out
