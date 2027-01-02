"""Generated from Smithy shape ``com.amazonaws.mediatailor#__listOfScheduleAdBreak``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.schedule_ad_break

__listOfScheduleAdBreak: TypeAlias = list[
    "capo_mediatailor.types.schedule_ad_break.ScheduleAdBreak"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfScheduleAdBreak:
    import capo_mediatailor.types.schedule_ad_break

    out: __listOfScheduleAdBreak = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.schedule_ad_break._deserialize_json(item))
    return out
