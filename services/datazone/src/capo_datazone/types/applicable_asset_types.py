"""Generated from Smithy shape ``com.amazonaws.datazone#ApplicableAssetTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.type_name

ApplicableAssetTypes: TypeAlias = list["capo_datazone.types.type_name.TypeName"]


# --- restJson1 ser/de ---
def _serialize_json(value: ApplicableAssetTypes) -> list:
    return list(value)


def _deserialize_json(data: list) -> ApplicableAssetTypes:
    return [item for item in data if item is not None]
