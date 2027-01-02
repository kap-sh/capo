"""Generated from Smithy shape ``com.amazonaws.billingconductor#PricingRuleArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.pricing_rule_arn

PricingRuleArns: TypeAlias = list[
    "capo_billingconductor.types.pricing_rule_arn.PricingRuleArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PricingRuleArns) -> list:
    return list(value)


def _deserialize_json(data: list) -> PricingRuleArns:
    return [item for item in data if item is not None]
