"""Generated from Smithy shape ``com.amazonaws.mediatailor#__listOfPrefetchSchedule``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.prefetch_schedule

__listOfPrefetchSchedule: TypeAlias = list[
    "capo_mediatailor.types.prefetch_schedule.PrefetchSchedule"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfPrefetchSchedule:
    import capo_mediatailor.types.prefetch_schedule

    out: __listOfPrefetchSchedule = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.prefetch_schedule._deserialize_json(item))
    return out
