"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#CategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.category

CategoryList: TypeAlias = list["capo_marketplace_discovery.types.category.Category"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CategoryList:
    import capo_marketplace_discovery.types.category

    out: CategoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_marketplace_discovery.types.category._deserialize_json(item))
    return out
