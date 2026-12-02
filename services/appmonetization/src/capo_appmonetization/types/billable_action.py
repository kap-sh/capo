"""Generated from Smithy shape ``com.amazonaws.appmonetization#BillableAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.action_name
    import capo_appmonetization.types.billable_unit
    import capo_appmonetization.types.cost_amount
    import capo_appmonetization.types.non_negative_quantity
    import capo_appmonetization.types.positive_quantity


class BillableAction(TypedDict, closed=True):
    name: NotRequired["capo_appmonetization.types.action_name.ActionName"]
    """Action name, used as the metric key in `plans`, `unitPrices` and `creditPacks`. Unique within the request. Required when there is more than one action. Absent with exactly one action: `usage`."""
    unit: NotRequired["capo_appmonetization.types.billable_unit.BillableUnit"]
    """Unit the action is counted in, for example `lesson` or `report`. Defaults to `name`."""
    unit_cost: NotRequired["capo_appmonetization.types.cost_amount.CostAmount"]
    """Cost to serve one unit, in USD. Give it on every action or on none: required when another action has `unitCost`, and when `costs.source` is ACTUALS, LIVE or ESTIMATE. Absent on every action: cost to serve is not checked (`costs.source` NONE). When any action's `unitCost` is 0, `costs.source` is required."""
    typical_monthly_usage: (
        "capo_appmonetization.types.positive_quantity.PositiveQuantity"
    )
    """Typical number of units one user consumes per month."""
    minutes_saved: NotRequired[
        "capo_appmonetization.types.non_negative_quantity.NonNegativeQuantity"
    ]
    """Minutes one unit saves a customer compared with doing the task by hand. Sets the value of one use, together with `hourlyRate` (required with it): `minutesSaved` / 60 x `hourlyRate` x the value share that `valueShare` describes. Give at most one of `minutesSaved`, `moneySaved` and `valuePerUse` per action: a request that gives two on the same action is rejected. Rejected with `valueKind` EXPERIENTIAL, as are `moneySaved` and `valuePerUse`. Absent: this action's value, if any, is `moneySaved` or `valuePerUse` (see `valuePerUse` for no value)."""
    money_saved: NotRequired["capo_appmonetization.types.cost_amount.CostAmount"]
    """Money one use saves the buyer, in USD: what they would otherwise spend on it (a service, a contractor, compute or paid staff time). The server values one use at a share of it; the share is set server-side, not an input (`valueShare` does not apply). Give at most one of `minutesSaved`, `moneySaved` and `valuePerUse` per action: a request that gives two on the same action is rejected. Use `valuePerUse` when you have already worked out the dollar value of one use. Rejected with `valueKind` EXPERIENTIAL. Absent: this action's value, if any, is `minutesSaved` or `valuePerUse` (see `valuePerUse` for no value)."""
    value_per_use: NotRequired["capo_appmonetization.types.cost_amount.CostAmount"]
    """Value of one unit to a typical customer, in USD: the final dollar value of one use (`valueShare` does not apply), for an action that saves no time or money but has a dollar value (for example a lead worth 2 USD). Give at most one of `minutesSaved`, `moneySaved` and `valuePerUse` per action: a request that gives two on the same action is rejected. One of them is required when another action has a value basis (0 is allowed). When no action has a value basis and there is no experiential estimate (see `valueKind`), the price is based on cost (and comparables, if opted in, or `planOptions.publishedPrice`) and the confidence is LOW. For an action whose value is the time it saves, give `minutesSaved` instead; say how the figures were worked out in `context.valueBasis`. Rejected with `valueKind` EXPERIENTIAL."""


# --- restJson1 ser/de ---
def serialize_json(value: BillableAction) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "unit" in value:
        out["unit"] = value["unit"]
    if "unit_cost" in value:
        out["unitCost"] = (
            "NaN"
            if value["unit_cost"] != value["unit_cost"]
            else "Infinity"
            if value["unit_cost"] == float("inf")
            else "-Infinity"
            if value["unit_cost"] == float("-inf")
            else value["unit_cost"]
        )
    out["typicalMonthlyUsage"] = (
        "NaN"
        if value["typical_monthly_usage"] != value["typical_monthly_usage"]
        else "Infinity"
        if value["typical_monthly_usage"] == float("inf")
        else "-Infinity"
        if value["typical_monthly_usage"] == float("-inf")
        else value["typical_monthly_usage"]
    )
    if "minutes_saved" in value:
        out["minutesSaved"] = (
            "NaN"
            if value["minutes_saved"] != value["minutes_saved"]
            else "Infinity"
            if value["minutes_saved"] == float("inf")
            else "-Infinity"
            if value["minutes_saved"] == float("-inf")
            else value["minutes_saved"]
        )
    if "money_saved" in value:
        out["moneySaved"] = (
            "NaN"
            if value["money_saved"] != value["money_saved"]
            else "Infinity"
            if value["money_saved"] == float("inf")
            else "-Infinity"
            if value["money_saved"] == float("-inf")
            else value["money_saved"]
        )
    if "value_per_use" in value:
        out["valuePerUse"] = (
            "NaN"
            if value["value_per_use"] != value["value_per_use"]
            else "Infinity"
            if value["value_per_use"] == float("inf")
            else "-Infinity"
            if value["value_per_use"] == float("-inf")
            else value["value_per_use"]
        )
    return out


def deserialize_json(data: dict) -> BillableAction:
    out: BillableAction = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("unit") is not None:
        out["unit"] = data["unit"]
    if data.get("unitCost") is not None:
        out["unit_cost"] = float(data["unitCost"])
    if data.get("typicalMonthlyUsage") is not None:
        out["typical_monthly_usage"] = float(data["typicalMonthlyUsage"])
    else:
        out["typical_monthly_usage"] = 0.0
    if data.get("minutesSaved") is not None:
        out["minutes_saved"] = float(data["minutesSaved"])
    if data.get("moneySaved") is not None:
        out["money_saved"] = float(data["moneySaved"])
    if data.get("valuePerUse") is not None:
        out["value_per_use"] = float(data["valuePerUse"])
    return out
