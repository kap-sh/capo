"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfAssetEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.asset_entry

ListOfAssetEntry: TypeAlias = list["capo_dataexchange.types.asset_entry.AssetEntry"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfAssetEntry:
    import capo_dataexchange.types.asset_entry

    out: ListOfAssetEntry = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dataexchange.types.asset_entry._deserialize_json(item))
    return out
