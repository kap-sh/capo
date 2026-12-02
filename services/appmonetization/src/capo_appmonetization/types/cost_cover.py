"""Generated from Smithy shape ``com.amazonaws.appmonetization#CostCover``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.margin_fraction
    import capo_appmonetization.types.price


class CostCover(TypedDict, closed=True):
    margin: "capo_appmonetization.types.margin_fraction.MarginFraction"
    """The target margin this price covers."""
    price: "capo_appmonetization.types.price.Price"
    """Up to 4 decimal places."""


# --- restJson1 ser/de ---
def serialize_json(value: CostCover) -> dict:
    out: dict = {}
    out["margin"] = (
        "NaN"
        if value["margin"] != value["margin"]
        else "Infinity"
        if value["margin"] == float("inf")
        else "-Infinity"
        if value["margin"] == float("-inf")
        else value["margin"]
    )
    import capo_appmonetization.types.price

    out["price"] = capo_appmonetization.types.price.serialize_json(value["price"])
    return out


def deserialize_json(data: dict) -> CostCover:
    out: CostCover = {}  # type: ignore[typeddict-item]
    if data.get("margin") is not None:
        out["margin"] = float(data["margin"])
    else:
        out["margin"] = 0.0
    if data.get("price") is not None:
        import capo_appmonetization.types.price

        out["price"] = capo_appmonetization.types.price.deserialize_json(data["price"])
    else:
        raise DeserializationError("CostCover.price required")
    return out
