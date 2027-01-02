"""Generated from Smithy shape ``com.amazonaws.cognitosync#DatasetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_sync.types.dataset

DatasetList: TypeAlias = list["capo_cognito_sync.types.dataset.Dataset"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DatasetList:
    import capo_cognito_sync.types.dataset

    out: DatasetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cognito_sync.types.dataset._deserialize_json(item))
    return out
