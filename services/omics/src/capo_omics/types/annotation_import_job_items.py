"""Generated from Smithy shape ``com.amazonaws.omics#AnnotationImportJobItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.annotation_import_job_item

AnnotationImportJobItems: TypeAlias = list[
    "capo_omics.types.annotation_import_job_item.AnnotationImportJobItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnnotationImportJobItems:
    import capo_omics.types.annotation_import_job_item

    out: AnnotationImportJobItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.annotation_import_job_item._deserialize_json(item))
    return out
