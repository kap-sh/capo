"""Generated from Smithy shape ``com.amazonaws.billingconductor#ListPricingRulesFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.pricing_rule_arns


class ListPricingRulesFilter(TypedDict, closed=True):
    arns: NotRequired["capo_billingconductor.types.pricing_rule_arns.PricingRuleArns"]
    """<p>A list containing the pricing rule Amazon Resource Names (ARNs) to include in the API response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListPricingRulesFilter) -> dict:
    out: dict = {}
    if "arns" in value:
        import capo_billingconductor.types.pricing_rule_arns

        out["Arns"] = capo_billingconductor.types.pricing_rule_arns._serialize_json(
            value["arns"]
        )
    return out
