"""Generated from Smithy shape ``com.amazonaws.arczonalshift#BlockedDates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_zonal_shift.types.blocked_date

BlockedDates: TypeAlias = list["capo_arc_zonal_shift.types.blocked_date.BlockedDate"]


# --- restJson1 ser/de ---
def _serialize_json(value: BlockedDates) -> list:
    return list(value)


def _deserialize_json(data: list) -> BlockedDates:
    return [item for item in data if item is not None]
