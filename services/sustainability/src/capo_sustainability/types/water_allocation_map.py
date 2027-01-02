"""Generated from Smithy shape ``com.amazonaws.sustainability#WaterAllocationMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sustainability.types.water_allocation
    import capo_sustainability.types.water_allocation_type

WaterAllocationMap: TypeAlias = dict[
    "capo_sustainability.types.water_allocation_type.WaterAllocationType",
    "capo_sustainability.types.water_allocation.WaterAllocation",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WaterAllocationMap:
    out: WaterAllocationMap = {}
    for key, value in data.items():
        import capo_sustainability.types.water_allocation_type

        if value is None:
            continue
        import capo_sustainability.types.water_allocation

        out[capo_sustainability.types.water_allocation_type._deserialize_json(key)] = (
            capo_sustainability.types.water_allocation._deserialize_json(value)
        )
    return out
