"""Generated from Smithy shape ``com.amazonaws.appmonetization#UnitPriceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.unit_price

UnitPriceList: TypeAlias = list["capo_appmonetization.types.unit_price.UnitPrice"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> UnitPriceList:
    import capo_appmonetization.types.unit_price

    out: UnitPriceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.unit_price.deserialize_json(item))
    return out
