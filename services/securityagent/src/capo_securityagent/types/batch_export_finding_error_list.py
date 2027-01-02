"""Generated from Smithy shape ``com.amazonaws.securityagent#BatchExportFindingErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.batch_export_finding_error

BatchExportFindingErrorList: TypeAlias = list[
    "capo_securityagent.types.batch_export_finding_error.BatchExportFindingError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchExportFindingErrorList:
    import capo_securityagent.types.batch_export_finding_error

    out: BatchExportFindingErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.batch_export_finding_error._deserialize_json(item)
        )
    return out
