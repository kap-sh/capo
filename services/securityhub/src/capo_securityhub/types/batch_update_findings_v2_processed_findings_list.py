"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchUpdateFindingsV2ProcessedFindingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.batch_update_findings_v2_processed_finding

BatchUpdateFindingsV2ProcessedFindingsList: TypeAlias = list[
    "capo_securityhub.types.batch_update_findings_v2_processed_finding.BatchUpdateFindingsV2ProcessedFinding"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchUpdateFindingsV2ProcessedFindingsList:
    import capo_securityhub.types.batch_update_findings_v2_processed_finding

    out: BatchUpdateFindingsV2ProcessedFindingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.batch_update_findings_v2_processed_finding._deserialize_json(
                item
            )
        )
    return out
