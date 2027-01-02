"""Generated from Smithy shape ``com.amazonaws.arczonalshift#ZonalShiftsInResource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_zonal_shift.types.zonal_shift_in_resource

ZonalShiftsInResource: TypeAlias = list[
    "capo_arc_zonal_shift.types.zonal_shift_in_resource.ZonalShiftInResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ZonalShiftsInResource:
    import capo_arc_zonal_shift.types.zonal_shift_in_resource

    out: ZonalShiftsInResource = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_zonal_shift.types.zonal_shift_in_resource._deserialize_json(item)
        )
    return out
