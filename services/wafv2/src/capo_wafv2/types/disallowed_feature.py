"""Generated from Smithy shape ``com.amazonaws.wafv2#DisallowedFeature``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.pricing_plan_feature_name
    import capo_wafv2.types.required_pricing_plan_name


class DisallowedFeature(TypedDict, closed=True):
    feature: NotRequired[
        "capo_wafv2.types.pricing_plan_feature_name.PricingPlanFeatureName"
    ]
    """<p>The name of the disallowed WAF feature.</p>"""
    required_pricing_plan: NotRequired[
        "capo_wafv2.types.required_pricing_plan_name.RequiredPricingPlanName"
    ]
    """<p>The name of the CloudFront pricing plan required to use the WAF feature.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisallowedFeature:
    out: DisallowedFeature = {}  # type: ignore[typeddict-item]
    if data.get("Feature") is not None:
        out["feature"] = data["Feature"]
    if data.get("RequiredPricingPlan") is not None:
        out["required_pricing_plan"] = data["RequiredPricingPlan"]
    return out
