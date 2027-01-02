"""Generated from Smithy shape ``com.amazonaws.billingconductor#PricingPlanArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.pricing_plan_arn

PricingPlanArns: TypeAlias = list[
    "capo_billingconductor.types.pricing_plan_arn.PricingPlanArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PricingPlanArns) -> list:
    return list(value)


def _deserialize_json(data: list) -> PricingPlanArns:
    return [item for item in data if item is not None]
