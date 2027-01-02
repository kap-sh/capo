"""Generated from Smithy shape ``com.amazonaws.arczonalshift#AppliedWeights``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_zonal_shift.types.availability_zone
    import capo_arc_zonal_shift.types.weight

AppliedWeights: TypeAlias = dict[
    "capo_arc_zonal_shift.types.availability_zone.AvailabilityZone",
    "capo_arc_zonal_shift.types.weight.Weight",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AppliedWeights:
    out: AppliedWeights = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = float(value)
    return out
