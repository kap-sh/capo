"""Generated from Smithy shape ``com.amazonaws.costexplorer#CoverageCost``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.on_demand_cost


class CoverageCost(TypedDict, closed=True):
    on_demand_cost: NotRequired["capo_cost_explorer.types.on_demand_cost.OnDemandCost"]
    """<p>The cost of the On-Demand Instance usage that reservations didn't cover (the usage in <code>OnDemandHours</code>), at public On-Demand rates. It doesn't include Spot usage or usage that Savings Plans covered. This isn't your billed cost. It's 0 for usage that has no public On-Demand rate.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CoverageCost) -> dict:
    out: dict = {}
    if "on_demand_cost" in value:
        out["OnDemandCost"] = value["on_demand_cost"]
    return out


def deserialize_aws_json_1_1(data: dict) -> CoverageCost:
    out: CoverageCost = {}  # type: ignore[typeddict-item]
    if data.get("OnDemandCost") is not None:
        out["on_demand_cost"] = data["OnDemandCost"]
    return out
