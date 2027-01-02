"""Generated from Smithy shape ``com.amazonaws.sesv2#DailyVolumes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.daily_volume

DailyVolumes: TypeAlias = list["capo_sesv2.types.daily_volume.DailyVolume"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DailyVolumes:
    import capo_sesv2.types.daily_volume

    out: DailyVolumes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.daily_volume._deserialize_json(item))
    return out
