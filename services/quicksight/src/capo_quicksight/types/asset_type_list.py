"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_type

AssetTypeList: TypeAlias = list["capo_quicksight.types.asset_type.AssetType"]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetTypeList) -> list:
    import capo_quicksight.types.asset_type

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.asset_type._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AssetTypeList:
    import capo_quicksight.types.asset_type

    out: AssetTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.asset_type._deserialize_json(item))
    return out
