"""Generated from Smithy shape ``com.amazonaws.billingconductor#ListPricingPlansFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.pricing_plan_arns


class ListPricingPlansFilter(TypedDict, closed=True):
    arns: NotRequired["capo_billingconductor.types.pricing_plan_arns.PricingPlanArns"]
    """<p>A list of pricing plan Amazon Resource Names (ARNs) to retrieve information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListPricingPlansFilter) -> dict:
    out: dict = {}
    if "arns" in value:
        import capo_billingconductor.types.pricing_plan_arns

        out["Arns"] = capo_billingconductor.types.pricing_plan_arns._serialize_json(
            value["arns"]
        )
    return out
