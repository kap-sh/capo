"""Generated from Smithy shape ``com.amazonaws.appmonetization#TierBand``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.price
    import capo_appmonetization.types.tier_unit


class TierBand(TypedDict, closed=True):
    first_unit: "capo_appmonetization.types.tier_unit.TierUnit"
    """The first unit covered by this band."""
    last_unit: NotRequired["capo_appmonetization.types.tier_unit.TierUnit"]
    """The last unit covered by this band. Absent on the final, unbounded band."""
    unit_price: "capo_appmonetization.types.price.Price"
    """The per-unit price charged within this band."""


# --- restJson1 ser/de ---
def _serialize_json(value: TierBand) -> dict:
    out: dict = {}
    out["firstUnit"] = value["first_unit"]
    if "last_unit" in value:
        out["lastUnit"] = value["last_unit"]
    import capo_appmonetization.types.price

    out["unitPrice"] = capo_appmonetization.types.price._serialize_json(
        value["unit_price"]
    )
    return out


def _deserialize_json(data: dict) -> TierBand:
    out: TierBand = {}  # type: ignore[typeddict-item]
    if data.get("firstUnit") is not None:
        out["first_unit"] = data["firstUnit"]
    else:
        out["first_unit"] = 0
    if data.get("lastUnit") is not None:
        out["last_unit"] = data["lastUnit"]
    if data.get("unitPrice") is not None:
        import capo_appmonetization.types.price

        out["unit_price"] = capo_appmonetization.types.price._deserialize_json(
            data["unitPrice"]
        )
    else:
        raise DeserializationError("TierBand.unit_price required")
    return out
