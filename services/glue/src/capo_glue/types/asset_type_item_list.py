"""Generated from Smithy shape ``com.amazonaws.glue#AssetTypeItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.asset_type_item

AssetTypeItemList: TypeAlias = list["capo_glue.types.asset_type_item.AssetTypeItem"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssetTypeItemList:
    import capo_glue.types.asset_type_item

    out: AssetTypeItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.asset_type_item._deserialize_aws_json_1_1(item))
    return out
