"""Generated from Smithy shape ``com.amazonaws.supplychain#DataLakeDatasetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_supplychain.types.data_lake_dataset

DataLakeDatasetList: TypeAlias = list[
    "capo_supplychain.types.data_lake_dataset.DataLakeDataset"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataLakeDatasetList:
    import capo_supplychain.types.data_lake_dataset

    out: DataLakeDatasetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_supplychain.types.data_lake_dataset._deserialize_json(item))
    return out
