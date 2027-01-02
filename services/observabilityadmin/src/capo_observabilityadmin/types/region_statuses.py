"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#RegionStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.region_status

RegionStatuses: TypeAlias = list[
    "capo_observabilityadmin.types.region_status.RegionStatus"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RegionStatuses:
    import capo_observabilityadmin.types.region_status

    out: RegionStatuses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_observabilityadmin.types.region_status._deserialize_json(item))
    return out
