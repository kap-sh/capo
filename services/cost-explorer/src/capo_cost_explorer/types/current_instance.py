"""Generated from Smithy shape ``com.amazonaws.costexplorer#CurrentInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string
    import capo_cost_explorer.types.resource_details
    import capo_cost_explorer.types.resource_utilization
    import capo_cost_explorer.types.tag_values_list


class CurrentInstance(TypedDict, closed=True):
    resource_id: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>Resource ID of the current instance.</p>"""
    instance_name: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The name that you given an instance. This field shows as blank if you haven't given the instance a name.</p>"""
    tags: NotRequired["capo_cost_explorer.types.tag_values_list.TagValuesList"]
    """<p>Cost allocation resource tags that are applied to the instance.</p>"""
    resource_details: NotRequired[
        "capo_cost_explorer.types.resource_details.ResourceDetails"
    ]
    """<p>Details about the resource and utilization.</p>"""
    resource_utilization: NotRequired[
        "capo_cost_explorer.types.resource_utilization.ResourceUtilization"
    ]
    """<p>Utilization information of the current instance during the lookback period.</p>"""
    reservation_covered_hours_in_lookback_period: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The number of hours during the lookback period that's covered by reservations.</p>"""
    savings_plans_covered_hours_in_lookback_period: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The number of hours during the lookback period that's covered by Savings Plans.</p>"""
    on_demand_hours_in_lookback_period: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The number of hours during the lookback period that's billed at On-Demand rates.</p>"""
    total_running_hours_in_lookback_period: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The total number of hours that the instance ran during the lookback period.</p>"""
    monthly_cost: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The current On-Demand cost of operating this instance on a monthly basis.</p>"""
    currency_code: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The currency code that Amazon Web Services used to calculate the costs for this instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CurrentInstance:
    out: CurrentInstance = {}  # type: ignore[typeddict-item]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("InstanceName") is not None:
        out["instance_name"] = data["InstanceName"]
    if data.get("Tags") is not None:
        import capo_cost_explorer.types.tag_values_list

        out["tags"] = (
            capo_cost_explorer.types.tag_values_list._deserialize_aws_json_1_1(
                data["Tags"]
            )
        )
    if data.get("ResourceDetails") is not None:
        import capo_cost_explorer.types.resource_details

        out["resource_details"] = (
            capo_cost_explorer.types.resource_details._deserialize_aws_json_1_1(
                data["ResourceDetails"]
            )
        )
    if data.get("ResourceUtilization") is not None:
        import capo_cost_explorer.types.resource_utilization

        out["resource_utilization"] = (
            capo_cost_explorer.types.resource_utilization._deserialize_aws_json_1_1(
                data["ResourceUtilization"]
            )
        )
    if data.get("ReservationCoveredHoursInLookbackPeriod") is not None:
        out["reservation_covered_hours_in_lookback_period"] = data[
            "ReservationCoveredHoursInLookbackPeriod"
        ]
    if data.get("SavingsPlansCoveredHoursInLookbackPeriod") is not None:
        out["savings_plans_covered_hours_in_lookback_period"] = data[
            "SavingsPlansCoveredHoursInLookbackPeriod"
        ]
    if data.get("OnDemandHoursInLookbackPeriod") is not None:
        out["on_demand_hours_in_lookback_period"] = data[
            "OnDemandHoursInLookbackPeriod"
        ]
    if data.get("TotalRunningHoursInLookbackPeriod") is not None:
        out["total_running_hours_in_lookback_period"] = data[
            "TotalRunningHoursInLookbackPeriod"
        ]
    if data.get("MonthlyCost") is not None:
        out["monthly_cost"] = data["MonthlyCost"]
    if data.get("CurrencyCode") is not None:
        out["currency_code"] = data["CurrencyCode"]
    return out
