"""Generated from Smithy shape ``com.amazonaws.finspacedata#DatasetList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_finspace_data.types.dataset

DatasetList: TypeAlias = list["capo_finspace_data.types.dataset.Dataset"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DatasetList:
    import capo_finspace_data.types.dataset

    out: DatasetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace_data.types.dataset._deserialize_json(item))
    return out


def _redact_sensitive(value: DatasetList) -> list[Any]:
    import capo_finspace_data.types.dataset

    return [capo_finspace_data.types.dataset._redact_sensitive(item) for item in value]
