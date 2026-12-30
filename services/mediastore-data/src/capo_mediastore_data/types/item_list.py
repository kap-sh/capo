"""Generated from Smithy shape ``com.amazonaws.mediastoredata#ItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediastore_data.types.item

ItemList: TypeAlias = list["capo_mediastore_data.types.item.Item"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ItemList:
    import capo_mediastore_data.types.item

    out: ItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediastore_data.types.item.deserialize_json(item))
    return out
