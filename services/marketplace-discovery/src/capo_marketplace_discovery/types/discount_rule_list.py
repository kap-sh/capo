"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#DiscountRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.discount_rule

DiscountRuleList: TypeAlias = list[
    "capo_marketplace_discovery.types.discount_rule.DiscountRule"
]


# --- restJson1 ser/de ---
def serialize_json(value: DiscountRuleList) -> list:
    import capo_marketplace_discovery.types.discount_rule

    out: list = []
    for item in value:
        out.append(capo_marketplace_discovery.types.discount_rule.serialize_json(item))
    return out


def deserialize_json(data: list) -> DiscountRuleList:
    import capo_marketplace_discovery.types.discount_rule

    out: DiscountRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.discount_rule.deserialize_json(item)
        )
    return out
