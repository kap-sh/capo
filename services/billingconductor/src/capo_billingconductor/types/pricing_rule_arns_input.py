"""Generated from Smithy shape ``com.amazonaws.billingconductor#PricingRuleArnsInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.pricing_rule_arn

PricingRuleArnsInput: TypeAlias = list[
    "capo_billingconductor.types.pricing_rule_arn.PricingRuleArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PricingRuleArnsInput) -> list:
    return list(value)
