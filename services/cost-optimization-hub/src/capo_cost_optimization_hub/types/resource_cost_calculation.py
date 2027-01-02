"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#ResourceCostCalculation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.resource_pricing
    import capo_cost_optimization_hub.types.usage_list


class ResourceCostCalculation(TypedDict, closed=True):
    usages: NotRequired["capo_cost_optimization_hub.types.usage_list.UsageList"]
    """<p>Usage details of the resource recommendation.</p>"""
    pricing: NotRequired[
        "capo_cost_optimization_hub.types.resource_pricing.ResourcePricing"
    ]
    """<p>Pricing details of the resource recommendation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ResourceCostCalculation:
    out: ResourceCostCalculation = {}  # type: ignore[typeddict-item]
    if data.get("usages") is not None:
        import capo_cost_optimization_hub.types.usage_list

        out["usages"] = (
            capo_cost_optimization_hub.types.usage_list._deserialize_aws_json_1_0(
                data["usages"]
            )
        )
    if data.get("pricing") is not None:
        import capo_cost_optimization_hub.types.resource_pricing

        out["pricing"] = (
            capo_cost_optimization_hub.types.resource_pricing._deserialize_aws_json_1_0(
                data["pricing"]
            )
        )
    return out
