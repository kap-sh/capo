"""Generated from Smithy shape ``com.amazonaws.omics#StartReadSetImportJobSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.start_read_set_import_job_source_item

StartReadSetImportJobSourceList: TypeAlias = list[
    "capo_omics.types.start_read_set_import_job_source_item.StartReadSetImportJobSourceItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StartReadSetImportJobSourceList) -> list:
    import capo_omics.types.start_read_set_import_job_source_item

    out: list = []
    for item in value:
        out.append(
            capo_omics.types.start_read_set_import_job_source_item._serialize_json(item)
        )
    return out
