"""Generated from Smithy shape ``com.amazonaws.arczonalshift#AutoshiftsInResource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_zonal_shift.types.autoshift_in_resource

AutoshiftsInResource: TypeAlias = list[
    "capo_arc_zonal_shift.types.autoshift_in_resource.AutoshiftInResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutoshiftsInResource:
    import capo_arc_zonal_shift.types.autoshift_in_resource

    out: AutoshiftsInResource = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_zonal_shift.types.autoshift_in_resource._deserialize_json(item)
        )
    return out
