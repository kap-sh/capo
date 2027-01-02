"""Generated from Smithy shape ``com.amazonaws.datazone#SubscribedAssets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.subscribed_asset

SubscribedAssets: TypeAlias = list[
    "capo_datazone.types.subscribed_asset.SubscribedAsset"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubscribedAssets:
    import capo_datazone.types.subscribed_asset

    out: SubscribedAssets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.subscribed_asset._deserialize_json(item))
    return out
