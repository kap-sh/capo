"""Generated from Smithy shape ``com.amazonaws.appmonetization#OneTimePriceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.one_time_price

OneTimePriceList: TypeAlias = list[
    "capo_appmonetization.types.one_time_price.OneTimePrice"
]


# --- restJson1 ser/de ---
def serialize_json(value: OneTimePriceList) -> list:
    import capo_appmonetization.types.one_time_price

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.one_time_price.serialize_json(item))
    return out


def deserialize_json(data: list) -> OneTimePriceList:
    import capo_appmonetization.types.one_time_price

    out: OneTimePriceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.one_time_price.deserialize_json(item))
    return out
