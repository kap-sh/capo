"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#DiscountPricingTerm``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.discount_rule_list
    import capo_marketplace_discovery.types.term_id
    import capo_marketplace_discovery.types.term_type


class DiscountPricingTerm(TypedDict, closed=True):
    id: "capo_marketplace_discovery.types.term_id.TermId"
    """<p>The unique identifier of the term.</p>"""
    type: "capo_marketplace_discovery.types.term_type.TermType"
    """<p>The category of the term.</p>"""
    discounts: "capo_marketplace_discovery.types.discount_rule_list.DiscountRuleList"
    """<p>The discount rules for this term.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DiscountPricingTerm) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    import capo_marketplace_discovery.types.term_type

    out["type"] = capo_marketplace_discovery.types.term_type.serialize_json(
        value["type"]
    )
    import capo_marketplace_discovery.types.discount_rule_list

    out["discounts"] = (
        capo_marketplace_discovery.types.discount_rule_list.serialize_json(
            value["discounts"]
        )
    )
    return out


def deserialize_json(data: dict) -> DiscountPricingTerm:
    out: DiscountPricingTerm = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("type") is not None:
        import capo_marketplace_discovery.types.term_type

        out["type"] = capo_marketplace_discovery.types.term_type.deserialize_json(
            data["type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_marketplace_discovery.types.term_type.TermType", ""
        )
    if data.get("discounts") is not None:
        import capo_marketplace_discovery.types.discount_rule_list

        out["discounts"] = (
            capo_marketplace_discovery.types.discount_rule_list.deserialize_json(
                data["discounts"]
            )
        )
    else:
        out["discounts"] = []
    return out
