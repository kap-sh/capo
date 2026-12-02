"""Generated from Smithy shape ``com.amazonaws.appmonetization#ModelComparison``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.fraction
    import capo_appmonetization.types.price
    import capo_appmonetization.types.pricing_model
    import capo_appmonetization.types.signed_usd_amount


class ModelComparison(TypedDict, closed=True):
    pricing_model: "capo_appmonetization.types.pricing_model.PricingModel"
    """The pricing model. With a value estimate a per-use model is listed as PER_USE, also when `pricingModel` is PER_USE_SPLIT; without one the only row is `pricingModel`."""
    monthly_profit: "capo_appmonetization.types.signed_usd_amount.SignedUsdAmount"
    """Modeled monthly profit, which can be negative."""
    monthly_revenue: "capo_appmonetization.types.price.Price"
    """Modeled monthly revenue."""
    margin: NotRequired["float"]
    """Profit as a share of revenue, to 2 decimal places. Absent when revenue is zero."""
    paid_share: "capo_appmonetization.types.fraction.Fraction"
    """Modeled share of potential customers who pay, to 2 decimal places."""


# --- restJson1 ser/de ---
def serialize_json(value: ModelComparison) -> dict:
    out: dict = {}
    import capo_appmonetization.types.pricing_model

    out["pricingModel"] = capo_appmonetization.types.pricing_model.serialize_json(
        value["pricing_model"]
    )
    out["monthlyProfit"] = value["monthly_profit"]
    import capo_appmonetization.types.price

    out["monthlyRevenue"] = capo_appmonetization.types.price.serialize_json(
        value["monthly_revenue"]
    )
    if "margin" in value:
        out["margin"] = (
            "NaN"
            if value["margin"] != value["margin"]
            else "Infinity"
            if value["margin"] == float("inf")
            else "-Infinity"
            if value["margin"] == float("-inf")
            else value["margin"]
        )
    out["paidShare"] = (
        "NaN"
        if value["paid_share"] != value["paid_share"]
        else "Infinity"
        if value["paid_share"] == float("inf")
        else "-Infinity"
        if value["paid_share"] == float("-inf")
        else value["paid_share"]
    )
    return out


def deserialize_json(data: dict) -> ModelComparison:
    out: ModelComparison = {}  # type: ignore[typeddict-item]
    if data.get("pricingModel") is not None:
        import capo_appmonetization.types.pricing_model

        out["pricing_model"] = (
            capo_appmonetization.types.pricing_model.deserialize_json(
                data["pricingModel"]
            )
        )
    else:
        import typing

        out["pricing_model"] = typing.cast(
            "capo_appmonetization.types.pricing_model.PricingModel", ""
        )
    if data.get("monthlyProfit") is not None:
        out["monthly_profit"] = data["monthlyProfit"]
    else:
        out["monthly_profit"] = ""
    if data.get("monthlyRevenue") is not None:
        import capo_appmonetization.types.price

        out["monthly_revenue"] = capo_appmonetization.types.price.deserialize_json(
            data["monthlyRevenue"]
        )
    else:
        raise DeserializationError("ModelComparison.monthly_revenue required")
    if data.get("margin") is not None:
        out["margin"] = float(data["margin"])
    if data.get("paidShare") is not None:
        out["paid_share"] = float(data["paidShare"])
    else:
        out["paid_share"] = 0.0
    return out
