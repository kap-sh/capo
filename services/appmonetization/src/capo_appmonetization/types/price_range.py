"""Generated from Smithy shape ``com.amazonaws.appmonetization#PriceRange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.price


class PriceRange(TypedDict, closed=True):
    low: "capo_appmonetization.types.price.Price"
    """The lowest price in the range."""
    high: "capo_appmonetization.types.price.Price"
    """The highest price in the range."""


# --- restJson1 ser/de ---
def serialize_json(value: PriceRange) -> dict:
    out: dict = {}
    import capo_appmonetization.types.price

    out["low"] = capo_appmonetization.types.price.serialize_json(value["low"])
    import capo_appmonetization.types.price

    out["high"] = capo_appmonetization.types.price.serialize_json(value["high"])
    return out


def deserialize_json(data: dict) -> PriceRange:
    out: PriceRange = {}  # type: ignore[typeddict-item]
    if data.get("low") is not None:
        import capo_appmonetization.types.price

        out["low"] = capo_appmonetization.types.price.deserialize_json(data["low"])
    else:
        raise DeserializationError("PriceRange.low required")
    if data.get("high") is not None:
        import capo_appmonetization.types.price

        out["high"] = capo_appmonetization.types.price.deserialize_json(data["high"])
    else:
        raise DeserializationError("PriceRange.high required")
    return out
