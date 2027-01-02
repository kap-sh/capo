"""Generated from Smithy shape ``com.amazonaws.outposts#AssetListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.asset_info

AssetListDefinition: TypeAlias = list["capo_outposts.types.asset_info.AssetInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetListDefinition:
    import capo_outposts.types.asset_info

    out: AssetListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.asset_info._deserialize_json(item))
    return out
