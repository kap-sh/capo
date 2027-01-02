"""Generated from Smithy shape ``com.amazonaws.outposts#AssetInstanceCapacityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.asset_instance_type_capacity

AssetInstanceCapacityList: TypeAlias = list[
    "capo_outposts.types.asset_instance_type_capacity.AssetInstanceTypeCapacity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetInstanceCapacityList:
    import capo_outposts.types.asset_instance_type_capacity

    out: AssetInstanceCapacityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_outposts.types.asset_instance_type_capacity._deserialize_json(item)
        )
    return out
