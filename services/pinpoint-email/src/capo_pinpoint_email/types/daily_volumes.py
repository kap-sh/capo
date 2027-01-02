"""Generated from Smithy shape ``com.amazonaws.pinpointemail#DailyVolumes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_email.types.daily_volume

DailyVolumes: TypeAlias = list["capo_pinpoint_email.types.daily_volume.DailyVolume"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DailyVolumes:
    import capo_pinpoint_email.types.daily_volume

    out: DailyVolumes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint_email.types.daily_volume._deserialize_json(item))
    return out
