"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchUpdateFindingsUnprocessedFindingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.batch_update_findings_unprocessed_finding

BatchUpdateFindingsUnprocessedFindingsList: TypeAlias = list[
    "capo_securityhub.types.batch_update_findings_unprocessed_finding.BatchUpdateFindingsUnprocessedFinding"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchUpdateFindingsUnprocessedFindingsList:
    import capo_securityhub.types.batch_update_findings_unprocessed_finding

    out: BatchUpdateFindingsUnprocessedFindingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.batch_update_findings_unprocessed_finding._deserialize_json(
                item
            )
        )
    return out
