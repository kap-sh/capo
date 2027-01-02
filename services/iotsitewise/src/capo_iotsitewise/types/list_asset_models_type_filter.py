"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ListAssetModelsTypeFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_model_type

ListAssetModelsTypeFilter: TypeAlias = list[
    "capo_iotsitewise.types.asset_model_type.AssetModelType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListAssetModelsTypeFilter) -> list:
    import capo_iotsitewise.types.asset_model_type

    out: list = []
    for item in value:
        out.append(capo_iotsitewise.types.asset_model_type._serialize_json(item))
    return out
