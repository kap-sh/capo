"""Generated from Smithy shape ``com.amazonaws.billingconductor#CreatePricingRuleOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.pricing_rule_arn


class CreatePricingRuleOutput(TypedDict, closed=True):
    arn: NotRequired["capo_billingconductor.types.pricing_rule_arn.PricingRuleArn"]
    """<p> The Amazon Resource Name (ARN) of the created pricing rule. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePricingRuleOutput:
    out: CreatePricingRuleOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
