"""Generated from Smithy shape ``com.amazonaws.appmonetization#CostInputs``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.cost_amount
    import capo_appmonetization.types.cost_source
    import capo_appmonetization.types.margin_list
    import capo_appmonetization.types.unknown_cost_list


class CostInputs(TypedDict, closed=True):
    source: NotRequired["capo_appmonetization.types.cost_source.CostSource"]
    """Where the cost figures came from. Required when any `actions[].unitCost` is 0. Absent: NONE when no action has `unitCost`, ESTIMATE when every action has it. ACTUALS, LIVE and ESTIMATE need `unitCost` on every action."""
    unknown: NotRequired["capo_appmonetization.types.unknown_cost_list.UnknownCostList"]
    """Costs the developer knows exist but could not price, for example `email provider`. Omitted: the costs count as complete but unconfirmed, and the rendered text asks the developer to add any that are missing. Empty (`[]`): the developer confirmed there are no other costs. One or more items: the costs are incomplete, so `costs.status` in the response is INCOMPLETE and the confidence is LOW, and the rendered text names each item. With `source` NONE the items are only shown."""
    fixed_monthly_cost: NotRequired["capo_appmonetization.types.cost_amount.CostAmount"]
    """Fixed monthly cost to run the app in USD, including non-AWS fixed costs. Defaults to 0. It raises break-even (fixed cost per payer, with `market.expectedUsers`), so it can change the verdict and the price."""
    margins: NotRequired["capo_appmonetization.types.margin_list.MarginList"]
    """Margins the developer named, each in [0, 1). `costs.coverPrices` in the response shows the price that covers cost to serve at each margin above 0. The lowest margin also sets the lowest overage and credit-pack price per unit; order does not matter. With no value basis and no experiential estimate (see `valueKind`) the price is cost to serve at the lowest margin; omitted means a default margin of 0, labelled as a default, which prices at cost, the same as `[0]`. Omitted, or only 0: `costs.coverPrices` in the response is empty."""


# --- restJson1 ser/de ---
def serialize_json(value: CostInputs) -> dict:
    out: dict = {}
    if "source" in value:
        import capo_appmonetization.types.cost_source

        out["source"] = capo_appmonetization.types.cost_source.serialize_json(
            value["source"]
        )
    if "unknown" in value:
        import capo_appmonetization.types.unknown_cost_list

        out["unknown"] = capo_appmonetization.types.unknown_cost_list.serialize_json(
            value["unknown"]
        )
    if "fixed_monthly_cost" in value:
        out["fixedMonthlyCost"] = (
            "NaN"
            if value["fixed_monthly_cost"] != value["fixed_monthly_cost"]
            else "Infinity"
            if value["fixed_monthly_cost"] == float("inf")
            else "-Infinity"
            if value["fixed_monthly_cost"] == float("-inf")
            else value["fixed_monthly_cost"]
        )
    if "margins" in value:
        import capo_appmonetization.types.margin_list

        out["margins"] = capo_appmonetization.types.margin_list.serialize_json(
            value["margins"]
        )
    return out


def deserialize_json(data: dict) -> CostInputs:
    out: CostInputs = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        import capo_appmonetization.types.cost_source

        out["source"] = capo_appmonetization.types.cost_source.deserialize_json(
            data["source"]
        )
    if data.get("unknown") is not None:
        import capo_appmonetization.types.unknown_cost_list

        out["unknown"] = capo_appmonetization.types.unknown_cost_list.deserialize_json(
            data["unknown"]
        )
    if data.get("fixedMonthlyCost") is not None:
        out["fixed_monthly_cost"] = float(data["fixedMonthlyCost"])
    if data.get("margins") is not None:
        import capo_appmonetization.types.margin_list

        out["margins"] = capo_appmonetization.types.margin_list.deserialize_json(
            data["margins"]
        )
    return out


def redact_sensitive(value: CostInputs) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "unknown" in value:
        import capo_appmonetization.types.unknown_cost_list

        out["unknown"] = capo_appmonetization.types.unknown_cost_list.redact_sensitive(
            value["unknown"]
        )
    if "fixed_monthly_cost" in value:
        out["fixed_monthly_cost"] = "*** Sensitive Data Redacted ***"
    if "margins" in value:
        out["margins"] = "*** Sensitive Data Redacted ***"
    return out
