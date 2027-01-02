"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#DocumentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.document_item

DocumentList: TypeAlias = list[
    "capo_marketplace_discovery.types.document_item.DocumentItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DocumentList:
    import capo_marketplace_discovery.types.document_item

    out: DocumentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.document_item._deserialize_json(item)
        )
    return out
