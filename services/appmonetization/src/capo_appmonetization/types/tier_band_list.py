"""Generated from Smithy shape ``com.amazonaws.appmonetization#TierBandList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.tier_band

TierBandList: TypeAlias = list["capo_appmonetization.types.tier_band.TierBand"]


# --- restJson1 ser/de ---
def _serialize_json(value: TierBandList) -> list:
    import capo_appmonetization.types.tier_band

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.tier_band._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TierBandList:
    import capo_appmonetization.types.tier_band

    out: TierBandList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.tier_band._deserialize_json(item))
    return out
