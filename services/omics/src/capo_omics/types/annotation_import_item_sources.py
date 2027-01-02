"""Generated from Smithy shape ``com.amazonaws.omics#AnnotationImportItemSources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.annotation_import_item_source

AnnotationImportItemSources: TypeAlias = list[
    "capo_omics.types.annotation_import_item_source.AnnotationImportItemSource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnnotationImportItemSources) -> list:
    import capo_omics.types.annotation_import_item_source

    out: list = []
    for item in value:
        out.append(capo_omics.types.annotation_import_item_source._serialize_json(item))
    return out
