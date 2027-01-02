"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#RequestedChangeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.change

RequestedChangeList: TypeAlias = list["capo_marketplace_catalog.types.change.Change"]


# --- restJson1 ser/de ---
def _serialize_json(value: RequestedChangeList) -> list:
    import capo_marketplace_catalog.types.change

    out: list = []
    for item in value:
        out.append(capo_marketplace_catalog.types.change._serialize_json(item))
    return out
