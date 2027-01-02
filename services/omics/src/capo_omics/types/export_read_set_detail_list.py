"""Generated from Smithy shape ``com.amazonaws.omics#ExportReadSetDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.export_read_set_detail

ExportReadSetDetailList: TypeAlias = list[
    "capo_omics.types.export_read_set_detail.ExportReadSetDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExportReadSetDetailList:
    import capo_omics.types.export_read_set_detail

    out: ExportReadSetDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.export_read_set_detail._deserialize_json(item))
    return out
