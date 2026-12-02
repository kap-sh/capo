"""Generated from Smithy shape ``com.amazonaws.appmonetization#CustomChargeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.custom_charge

CustomChargeList: TypeAlias = list[
    "capo_appmonetization.types.custom_charge.CustomCharge"
]


# --- restJson1 ser/de ---
def serialize_json(value: CustomChargeList) -> list:
    import capo_appmonetization.types.custom_charge

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.custom_charge.serialize_json(item))
    return out


def deserialize_json(data: list) -> CustomChargeList:
    import capo_appmonetization.types.custom_charge

    out: CustomChargeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.custom_charge.deserialize_json(item))
    return out
