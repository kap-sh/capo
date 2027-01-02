"""Generated from Smithy shape ``com.amazonaws.billingconductor#UpdatePricingRuleInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.modifier_percentage
    import capo_billingconductor.types.pricing_rule_arn
    import capo_billingconductor.types.pricing_rule_description
    import capo_billingconductor.types.pricing_rule_name
    import capo_billingconductor.types.pricing_rule_type
    import capo_billingconductor.types.update_tiering_input


class UpdatePricingRuleInput(TypedDict, closed=True):
    arn: "capo_billingconductor.types.pricing_rule_arn.PricingRuleArn"
    """<p> The Amazon Resource Name (ARN) of the pricing rule to update. </p>"""
    name: NotRequired["capo_billingconductor.types.pricing_rule_name.PricingRuleName"]
    """<p> The new name of the pricing rule. The name must be unique to each pricing rule. </p>"""
    description: NotRequired[
        "capo_billingconductor.types.pricing_rule_description.PricingRuleDescription"
    ]
    """<p> The new description for the pricing rule. </p>"""
    type: NotRequired["capo_billingconductor.types.pricing_rule_type.PricingRuleType"]
    """<p> The new pricing rule type. </p>"""
    modifier_percentage: NotRequired[
        "capo_billingconductor.types.modifier_percentage.ModifierPercentage"
    ]
    """<p> The new modifier to show pricing plan rates as a percentage. Your entry will be rounded to the nearest 2 decimal places. </p>"""
    tiering: NotRequired[
        "capo_billingconductor.types.update_tiering_input.UpdateTieringInput"
    ]
    """<p> The set of tiering configurations for the pricing rule. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePricingRuleInput) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "type" in value:
        import capo_billingconductor.types.pricing_rule_type

        out["Type"] = capo_billingconductor.types.pricing_rule_type._serialize_json(
            value["type"]
        )
    if "modifier_percentage" in value:
        out["ModifierPercentage"] = (
            "NaN"
            if value["modifier_percentage"] != value["modifier_percentage"]
            else "Infinity"
            if value["modifier_percentage"] == float("inf")
            else "-Infinity"
            if value["modifier_percentage"] == float("-inf")
            else value["modifier_percentage"]
        )
    if "tiering" in value:
        import capo_billingconductor.types.update_tiering_input

        out["Tiering"] = (
            capo_billingconductor.types.update_tiering_input._serialize_json(
                value["tiering"]
            )
        )
    return out


def _redact_sensitive(value: UpdatePricingRuleInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
