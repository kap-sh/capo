"""Generated from Smithy shape ``com.amazonaws.omics#ImportReadSetJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.import_read_set_job_item

ImportReadSetJobList: TypeAlias = list[
    "capo_omics.types.import_read_set_job_item.ImportReadSetJobItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImportReadSetJobList:
    import capo_omics.types.import_read_set_job_item

    out: ImportReadSetJobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.import_read_set_job_item._deserialize_json(item))
    return out
