"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#ReservedInstancesPricing``."""

from typing_extensions import NotRequired, TypedDict


class ReservedInstancesPricing(TypedDict, closed=True):
    estimated_on_demand_cost: NotRequired["float"]
    """<p>The remaining On-Demand cost estimated to not be covered by the recommended reserved instance, over the length of the lookback period.</p>"""
    monthly_reservation_eligible_cost: NotRequired["float"]
    """<p>The cost of paying for the recommended reserved instance monthly.</p>"""
    savings_percentage: NotRequired["float"]
    """<p>The savings percentage relative to the total On-Demand costs that are associated with this instance.</p>"""
    estimated_monthly_amortized_reservation_cost: NotRequired["float"]
    """<p>The estimated cost of your recurring monthly fees for the recommended reserved instance across the month.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ReservedInstancesPricing:
    out: ReservedInstancesPricing = {}  # type: ignore[typeddict-item]
    if data.get("estimatedOnDemandCost") is not None:
        out["estimated_on_demand_cost"] = float(data["estimatedOnDemandCost"])
    if data.get("monthlyReservationEligibleCost") is not None:
        out["monthly_reservation_eligible_cost"] = float(
            data["monthlyReservationEligibleCost"]
        )
    if data.get("savingsPercentage") is not None:
        out["savings_percentage"] = float(data["savingsPercentage"])
    if data.get("estimatedMonthlyAmortizedReservationCost") is not None:
        out["estimated_monthly_amortized_reservation_cost"] = float(
            data["estimatedMonthlyAmortizedReservationCost"]
        )
    return out
