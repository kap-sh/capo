"""Generated from Smithy shape ``com.amazonaws.omics#RunExportList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.run_export

RunExportList: TypeAlias = list["capo_omics.types.run_export.RunExport"]


# --- restJson1 ser/de ---
def _serialize_json(value: RunExportList) -> list:
    return list(value)
