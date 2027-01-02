"""Generated from Smithy shape ``com.amazonaws.outposts#AssetInstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.asset_instance

AssetInstanceList: TypeAlias = list["capo_outposts.types.asset_instance.AssetInstance"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetInstanceList:
    import capo_outposts.types.asset_instance

    out: AssetInstanceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.asset_instance._deserialize_json(item))
    return out
