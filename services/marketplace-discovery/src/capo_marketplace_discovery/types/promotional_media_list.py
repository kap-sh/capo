"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PromotionalMediaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.promotional_media

PromotionalMediaList: TypeAlias = list[
    "capo_marketplace_discovery.types.promotional_media.PromotionalMedia"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PromotionalMediaList:
    import capo_marketplace_discovery.types.promotional_media

    out: PromotionalMediaList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.promotional_media._deserialize_json(item)
        )
    return out
