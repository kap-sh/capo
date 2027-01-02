"""Generated from Smithy shape ``com.amazonaws.omics#StartReferenceImportJobSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.start_reference_import_job_source_item

StartReferenceImportJobSourceList: TypeAlias = list[
    "capo_omics.types.start_reference_import_job_source_item.StartReferenceImportJobSourceItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StartReferenceImportJobSourceList) -> list:
    import capo_omics.types.start_reference_import_job_source_item

    out: list = []
    for item in value:
        out.append(
            capo_omics.types.start_reference_import_job_source_item._serialize_json(
                item
            )
        )
    return out
