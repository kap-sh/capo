"""Generated from Smithy shape ``com.amazonaws.appmonetization#CostOutcome``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.break_even_range
    import capo_appmonetization.types.cost_cover_list
    import capo_appmonetization.types.cost_cover_status
    import capo_appmonetization.types.plan_recommendation_cost_status


class CostOutcome(TypedDict, closed=True):
    status: "capo_appmonetization.types.plan_recommendation_cost_status.PlanRecommendationCostStatus"
    """Whether the costs behind `verdict` and `costs.breakEven` are complete."""
    cover_status: "capo_appmonetization.types.cost_cover_status.CostCoverStatus"
    """Whether the recommended price covers cost to serve as modeled, was raised to cover it, or could not cover it at any price."""
    cover_prices: "capo_appmonetization.types.cost_cover_list.CostCoverList"
    """The price that covers cost to serve at each margin above 0 in the request's `costs.margins`. Reference only."""
    break_even: NotRequired[
        "capo_appmonetization.types.break_even_range.BreakEvenRange"
    ]
    """Cost to serve one payer at the expected number of payers, at one tenth and at ten times."""
    implied_margin: NotRequired["float"]
    """Share of revenue left after cost to serve at the recommended price and expected scale, to 2 decimal places."""


# --- restJson1 ser/de ---
def serialize_json(value: CostOutcome) -> dict:
    out: dict = {}
    import capo_appmonetization.types.plan_recommendation_cost_status

    out["status"] = (
        capo_appmonetization.types.plan_recommendation_cost_status.serialize_json(
            value["status"]
        )
    )
    import capo_appmonetization.types.cost_cover_status

    out["coverStatus"] = capo_appmonetization.types.cost_cover_status.serialize_json(
        value["cover_status"]
    )
    import capo_appmonetization.types.cost_cover_list

    out["coverPrices"] = capo_appmonetization.types.cost_cover_list.serialize_json(
        value["cover_prices"]
    )
    if "break_even" in value:
        import capo_appmonetization.types.break_even_range

        out["breakEven"] = capo_appmonetization.types.break_even_range.serialize_json(
            value["break_even"]
        )
    if "implied_margin" in value:
        out["impliedMargin"] = (
            "NaN"
            if value["implied_margin"] != value["implied_margin"]
            else "Infinity"
            if value["implied_margin"] == float("inf")
            else "-Infinity"
            if value["implied_margin"] == float("-inf")
            else value["implied_margin"]
        )
    return out


def deserialize_json(data: dict) -> CostOutcome:
    out: CostOutcome = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_appmonetization.types.plan_recommendation_cost_status

        out["status"] = (
            capo_appmonetization.types.plan_recommendation_cost_status.deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_appmonetization.types.plan_recommendation_cost_status.PlanRecommendationCostStatus",
            "",
        )
    if data.get("coverStatus") is not None:
        import capo_appmonetization.types.cost_cover_status

        out["cover_status"] = (
            capo_appmonetization.types.cost_cover_status.deserialize_json(
                data["coverStatus"]
            )
        )
    else:
        import typing

        out["cover_status"] = typing.cast(
            "capo_appmonetization.types.cost_cover_status.CostCoverStatus", ""
        )
    if data.get("coverPrices") is not None:
        import capo_appmonetization.types.cost_cover_list

        out["cover_prices"] = (
            capo_appmonetization.types.cost_cover_list.deserialize_json(
                data["coverPrices"]
            )
        )
    else:
        out["cover_prices"] = []
    if data.get("breakEven") is not None:
        import capo_appmonetization.types.break_even_range

        out["break_even"] = (
            capo_appmonetization.types.break_even_range.deserialize_json(
                data["breakEven"]
            )
        )
    if data.get("impliedMargin") is not None:
        out["implied_margin"] = float(data["impliedMargin"])
    return out
