"""Generated from Smithy shape ``com.amazonaws.omics#AnnotationImportItemDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.annotation_import_item_detail

AnnotationImportItemDetails: TypeAlias = list[
    "capo_omics.types.annotation_import_item_detail.AnnotationImportItemDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnnotationImportItemDetails:
    import capo_omics.types.annotation_import_item_detail

    out: AnnotationImportItemDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_omics.types.annotation_import_item_detail._deserialize_json(item)
        )
    return out
