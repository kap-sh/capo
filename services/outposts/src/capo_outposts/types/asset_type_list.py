"""Generated from Smithy shape ``com.amazonaws.outposts#AssetTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.asset_type

AssetTypeList: TypeAlias = list["capo_outposts.types.asset_type.AssetType"]


# --- restJson1 ser/de ---
def serialize_json(value: AssetTypeList) -> list:
    import capo_outposts.types.asset_type

    out: list = []
    for item in value:
        out.append(capo_outposts.types.asset_type.serialize_json(item))
    return out
