"""Generated from Smithy shape ``com.amazonaws.appmonetization#BreakEvenPoint``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.modeled_count
    import capo_appmonetization.types.price


class BreakEvenPoint(TypedDict, closed=True):
    cost_per_payer: "capo_appmonetization.types.price.Price"
    """Monthly cost to serve one payer, including the payer's share of fixed cost and free users. Up to 4 decimal places."""
    payers: "capo_appmonetization.types.modeled_count.ModeledCount"
    """Modeled number of payers, as a whole number."""


# --- restJson1 ser/de ---
def serialize_json(value: BreakEvenPoint) -> dict:
    out: dict = {}
    import capo_appmonetization.types.price

    out["costPerPayer"] = capo_appmonetization.types.price.serialize_json(
        value["cost_per_payer"]
    )
    out["payers"] = (
        "NaN"
        if value["payers"] != value["payers"]
        else "Infinity"
        if value["payers"] == float("inf")
        else "-Infinity"
        if value["payers"] == float("-inf")
        else value["payers"]
    )
    return out


def deserialize_json(data: dict) -> BreakEvenPoint:
    out: BreakEvenPoint = {}  # type: ignore[typeddict-item]
    if data.get("costPerPayer") is not None:
        import capo_appmonetization.types.price

        out["cost_per_payer"] = capo_appmonetization.types.price.deserialize_json(
            data["costPerPayer"]
        )
    else:
        raise DeserializationError("BreakEvenPoint.cost_per_payer required")
    if data.get("payers") is not None:
        out["payers"] = float(data["payers"])
    else:
        out["payers"] = 0.0
    return out
