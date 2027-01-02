"""Generated from Smithy shape ``com.amazonaws.omics#AnnotationStoreItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.annotation_store_item

AnnotationStoreItems: TypeAlias = list[
    "capo_omics.types.annotation_store_item.AnnotationStoreItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnnotationStoreItems:
    import capo_omics.types.annotation_store_item

    out: AnnotationStoreItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.annotation_store_item._deserialize_json(item))
    return out
