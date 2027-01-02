"""Generated from Smithy shape ``com.amazonaws.omics#AnnotationStoreVersionItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.annotation_store_version_item

AnnotationStoreVersionItems: TypeAlias = list[
    "capo_omics.types.annotation_store_version_item.AnnotationStoreVersionItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnnotationStoreVersionItems:
    import capo_omics.types.annotation_store_version_item

    out: AnnotationStoreVersionItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_omics.types.annotation_store_version_item._deserialize_json(item)
        )
    return out
