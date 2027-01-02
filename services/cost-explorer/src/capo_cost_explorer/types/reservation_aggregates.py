"""Generated from Smithy shape ``com.amazonaws.costexplorer#ReservationAggregates``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.amortized_recurring_fee
    import capo_cost_explorer.types.amortized_upfront_fee
    import capo_cost_explorer.types.net_ri_savings
    import capo_cost_explorer.types.on_demand_cost_of_ri_hours_used
    import capo_cost_explorer.types.purchased_hours
    import capo_cost_explorer.types.purchased_units
    import capo_cost_explorer.types.realized_savings
    import capo_cost_explorer.types.ri_cost_for_unused_hours
    import capo_cost_explorer.types.total_actual_hours
    import capo_cost_explorer.types.total_actual_units
    import capo_cost_explorer.types.total_amortized_fee
    import capo_cost_explorer.types.total_potential_ri_savings
    import capo_cost_explorer.types.unrealized_savings
    import capo_cost_explorer.types.unused_hours
    import capo_cost_explorer.types.unused_units
    import capo_cost_explorer.types.utilization_percentage
    import capo_cost_explorer.types.utilization_percentage_in_units


class ReservationAggregates(TypedDict, closed=True):
    utilization_percentage: NotRequired[
        "capo_cost_explorer.types.utilization_percentage.UtilizationPercentage"
    ]
    """<p>The percentage of reservation time that you used.</p>"""
    utilization_percentage_in_units: NotRequired[
        "capo_cost_explorer.types.utilization_percentage_in_units.UtilizationPercentageInUnits"
    ]
    """<p>The percentage of Amazon EC2 reservation time that you used. It's converted to normalized units. Normalized units are available only for Amazon EC2 usage after November 11, 2017.</p>"""
    purchased_hours: NotRequired[
        "capo_cost_explorer.types.purchased_hours.PurchasedHours"
    ]
    """<p>How many reservation hours that you purchased.</p>"""
    purchased_units: NotRequired[
        "capo_cost_explorer.types.purchased_units.PurchasedUnits"
    ]
    """<p>The number of Amazon EC2 reservation hours that you purchased. It's converted to normalized units. Normalized units are available only for Amazon EC2 usage after November 11, 2017.</p>"""
    total_actual_hours: NotRequired[
        "capo_cost_explorer.types.total_actual_hours.TotalActualHours"
    ]
    """<p>The total number of reservation hours that you used.</p>"""
    total_actual_units: NotRequired[
        "capo_cost_explorer.types.total_actual_units.TotalActualUnits"
    ]
    """<p>The total number of Amazon EC2 reservation hours that you used. It's converted to normalized units. Normalized units are available only for Amazon EC2 usage after November 11, 2017.</p>"""
    unused_hours: NotRequired["capo_cost_explorer.types.unused_hours.UnusedHours"]
    """<p>The number of reservation hours that you didn't use.</p>"""
    unused_units: NotRequired["capo_cost_explorer.types.unused_units.UnusedUnits"]
    """<p>The number of Amazon EC2 reservation hours that you didn't use. It's converted to normalized units. Normalized units are available only for Amazon EC2 usage after November 11, 2017.</p>"""
    on_demand_cost_of_ri_hours_used: NotRequired[
        "capo_cost_explorer.types.on_demand_cost_of_ri_hours_used.OnDemandCostOfRIHoursUsed"
    ]
    """<p>How much your reservation costs if charged On-Demand rates.</p>"""
    net_ri_savings: NotRequired["capo_cost_explorer.types.net_ri_savings.NetRISavings"]
    """<p>How much you saved due to purchasing and utilizing reservation. Amazon Web Services calculates this by subtracting <code>TotalAmortizedFee</code> from <code>OnDemandCostOfRIHoursUsed</code>.</p>"""
    total_potential_ri_savings: NotRequired[
        "capo_cost_explorer.types.total_potential_ri_savings.TotalPotentialRISavings"
    ]
    """<p>How much you might save if you use your entire reservation.</p>"""
    amortized_upfront_fee: NotRequired[
        "capo_cost_explorer.types.amortized_upfront_fee.AmortizedUpfrontFee"
    ]
    """<p>The upfront cost of your reservation. It's amortized over the reservation period.</p>"""
    amortized_recurring_fee: NotRequired[
        "capo_cost_explorer.types.amortized_recurring_fee.AmortizedRecurringFee"
    ]
    """<p>The monthly cost of your reservation. It's amortized over the reservation period.</p>"""
    total_amortized_fee: NotRequired[
        "capo_cost_explorer.types.total_amortized_fee.TotalAmortizedFee"
    ]
    """<p>The total cost of your reservation. It's amortized over the reservation period.</p>"""
    ri_cost_for_unused_hours: NotRequired[
        "capo_cost_explorer.types.ri_cost_for_unused_hours.RICostForUnusedHours"
    ]
    """<p>The cost of unused hours for your reservation.</p>"""
    realized_savings: NotRequired[
        "capo_cost_explorer.types.realized_savings.RealizedSavings"
    ]
    """<p>The realized savings because of purchasing and using a reservation.</p>"""
    unrealized_savings: NotRequired[
        "capo_cost_explorer.types.unrealized_savings.UnrealizedSavings"
    ]
    """<p>The unrealized savings because of purchasing and using a reservation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReservationAggregates:
    out: ReservationAggregates = {}  # type: ignore[typeddict-item]
    if data.get("UtilizationPercentage") is not None:
        out["utilization_percentage"] = data["UtilizationPercentage"]
    if data.get("UtilizationPercentageInUnits") is not None:
        out["utilization_percentage_in_units"] = data["UtilizationPercentageInUnits"]
    if data.get("PurchasedHours") is not None:
        out["purchased_hours"] = data["PurchasedHours"]
    if data.get("PurchasedUnits") is not None:
        out["purchased_units"] = data["PurchasedUnits"]
    if data.get("TotalActualHours") is not None:
        out["total_actual_hours"] = data["TotalActualHours"]
    if data.get("TotalActualUnits") is not None:
        out["total_actual_units"] = data["TotalActualUnits"]
    if data.get("UnusedHours") is not None:
        out["unused_hours"] = data["UnusedHours"]
    if data.get("UnusedUnits") is not None:
        out["unused_units"] = data["UnusedUnits"]
    if data.get("OnDemandCostOfRIHoursUsed") is not None:
        out["on_demand_cost_of_ri_hours_used"] = data["OnDemandCostOfRIHoursUsed"]
    if data.get("NetRISavings") is not None:
        out["net_ri_savings"] = data["NetRISavings"]
    if data.get("TotalPotentialRISavings") is not None:
        out["total_potential_ri_savings"] = data["TotalPotentialRISavings"]
    if data.get("AmortizedUpfrontFee") is not None:
        out["amortized_upfront_fee"] = data["AmortizedUpfrontFee"]
    if data.get("AmortizedRecurringFee") is not None:
        out["amortized_recurring_fee"] = data["AmortizedRecurringFee"]
    if data.get("TotalAmortizedFee") is not None:
        out["total_amortized_fee"] = data["TotalAmortizedFee"]
    if data.get("RICostForUnusedHours") is not None:
        out["ri_cost_for_unused_hours"] = data["RICostForUnusedHours"]
    if data.get("RealizedSavings") is not None:
        out["realized_savings"] = data["RealizedSavings"]
    if data.get("UnrealizedSavings") is not None:
        out["unrealized_savings"] = data["UnrealizedSavings"]
    return out
