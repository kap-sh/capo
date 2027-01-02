"""Generated from Smithy shape ``com.amazonaws.omics#ExportReadSetJobDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.export_read_set_job_detail

ExportReadSetJobDetailList: TypeAlias = list[
    "capo_omics.types.export_read_set_job_detail.ExportReadSetJobDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExportReadSetJobDetailList:
    import capo_omics.types.export_read_set_job_detail

    out: ExportReadSetJobDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.export_read_set_job_detail._deserialize_json(item))
    return out
