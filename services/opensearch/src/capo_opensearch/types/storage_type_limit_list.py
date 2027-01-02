"""Generated from Smithy shape ``com.amazonaws.opensearch#StorageTypeLimitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.storage_type_limit

StorageTypeLimitList: TypeAlias = list[
    "capo_opensearch.types.storage_type_limit.StorageTypeLimit"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StorageTypeLimitList:
    import capo_opensearch.types.storage_type_limit

    out: StorageTypeLimitList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.storage_type_limit._deserialize_json(item))
    return out
