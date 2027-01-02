"""Generated from Smithy shape ``com.amazonaws.socialmessaging#MetaFlowAssetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_socialmessaging.types.meta_flow_asset

MetaFlowAssetList: TypeAlias = list[
    "capo_socialmessaging.types.meta_flow_asset.MetaFlowAsset"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetaFlowAssetList:
    import capo_socialmessaging.types.meta_flow_asset

    out: MetaFlowAssetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_socialmessaging.types.meta_flow_asset._deserialize_json(item))
    return out
