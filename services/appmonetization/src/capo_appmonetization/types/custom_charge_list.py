"""Generated from Smithy shape ``com.amazonaws.appmonetization#CustomChargeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.custom_charge

CustomChargeList: TypeAlias = list[
    "capo_appmonetization.types.custom_charge.CustomCharge"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomChargeList) -> list:
    import capo_appmonetization.types.custom_charge

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.custom_charge._serialize_json(item))
    return out
