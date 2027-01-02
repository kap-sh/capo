"""Generated from Smithy shape ``com.amazonaws.databrew#DatasetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.dataset

DatasetList: TypeAlias = list["capo_databrew.types.dataset.Dataset"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DatasetList:
    import capo_databrew.types.dataset

    out: DatasetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_databrew.types.dataset._deserialize_json(item))
    return out
