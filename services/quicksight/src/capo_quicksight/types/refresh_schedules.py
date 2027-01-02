"""Generated from Smithy shape ``com.amazonaws.quicksight#RefreshSchedules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.refresh_schedule

RefreshSchedules: TypeAlias = list[
    "capo_quicksight.types.refresh_schedule.RefreshSchedule"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RefreshSchedules:
    import capo_quicksight.types.refresh_schedule

    out: RefreshSchedules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.refresh_schedule._deserialize_json(item))
    return out
