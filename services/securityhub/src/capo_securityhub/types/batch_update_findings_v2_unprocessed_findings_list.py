"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchUpdateFindingsV2UnprocessedFindingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.batch_update_findings_v2_unprocessed_finding

BatchUpdateFindingsV2UnprocessedFindingsList: TypeAlias = list[
    "capo_securityhub.types.batch_update_findings_v2_unprocessed_finding.BatchUpdateFindingsV2UnprocessedFinding"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchUpdateFindingsV2UnprocessedFindingsList:
    import capo_securityhub.types.batch_update_findings_v2_unprocessed_finding

    out: BatchUpdateFindingsV2UnprocessedFindingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.batch_update_findings_v2_unprocessed_finding._deserialize_json(
                item
            )
        )
    return out
