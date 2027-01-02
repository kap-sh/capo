"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#GrantList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.grant_item

GrantList: TypeAlias = list["capo_marketplace_discovery.types.grant_item.GrantItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GrantList:
    import capo_marketplace_discovery.types.grant_item

    out: GrantList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_marketplace_discovery.types.grant_item._deserialize_json(item))
    return out
