"""Generated from Smithy shape ``com.amazonaws.lakeformation#StorageOptimizerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.storage_optimizer

StorageOptimizerList: TypeAlias = list[
    "capo_lakeformation.types.storage_optimizer.StorageOptimizer"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StorageOptimizerList:
    import capo_lakeformation.types.storage_optimizer

    out: StorageOptimizerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.storage_optimizer._deserialize_json(item))
    return out
