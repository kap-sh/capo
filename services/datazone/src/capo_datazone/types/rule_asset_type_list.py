"""Generated from Smithy shape ``com.amazonaws.datazone#RuleAssetTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.asset_type_identifier

RuleAssetTypeList: TypeAlias = list[
    "capo_datazone.types.asset_type_identifier.AssetTypeIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleAssetTypeList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RuleAssetTypeList:
    return [item for item in data if item is not None]
