"""Generated from Smithy shape ``com.amazonaws.arczonalshift#ZonalShiftSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_zonal_shift.types.zonal_shift_summary

ZonalShiftSummaries: TypeAlias = list[
    "capo_arc_zonal_shift.types.zonal_shift_summary.ZonalShiftSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ZonalShiftSummaries:
    import capo_arc_zonal_shift.types.zonal_shift_summary

    out: ZonalShiftSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_zonal_shift.types.zonal_shift_summary._deserialize_json(item)
        )
    return out
