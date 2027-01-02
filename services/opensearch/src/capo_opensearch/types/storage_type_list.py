"""Generated from Smithy shape ``com.amazonaws.opensearch#StorageTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.storage_type

StorageTypeList: TypeAlias = list["capo_opensearch.types.storage_type.StorageType"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StorageTypeList:
    import capo_opensearch.types.storage_type

    out: StorageTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.storage_type._deserialize_json(item))
    return out
