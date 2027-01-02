"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfAssetDestinationEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.asset_destination_entry

ListOfAssetDestinationEntry: TypeAlias = list[
    "capo_dataexchange.types.asset_destination_entry.AssetDestinationEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfAssetDestinationEntry) -> list:
    import capo_dataexchange.types.asset_destination_entry

    out: list = []
    for item in value:
        out.append(
            capo_dataexchange.types.asset_destination_entry._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> ListOfAssetDestinationEntry:
    import capo_dataexchange.types.asset_destination_entry

    out: ListOfAssetDestinationEntry = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dataexchange.types.asset_destination_entry._deserialize_json(item)
        )
    return out
