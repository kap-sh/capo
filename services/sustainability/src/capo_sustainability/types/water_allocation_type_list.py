"""Generated from Smithy shape ``com.amazonaws.sustainability#WaterAllocationTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sustainability.types.water_allocation_type

WaterAllocationTypeList: TypeAlias = list[
    "capo_sustainability.types.water_allocation_type.WaterAllocationType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WaterAllocationTypeList) -> list:
    import capo_sustainability.types.water_allocation_type

    out: list = []
    for item in value:
        out.append(
            capo_sustainability.types.water_allocation_type._serialize_json(item)
        )
    return out
