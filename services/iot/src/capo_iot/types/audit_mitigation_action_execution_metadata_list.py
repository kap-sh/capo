"""Generated from Smithy shape ``com.amazonaws.iot#AuditMitigationActionExecutionMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.audit_mitigation_action_execution_metadata

AuditMitigationActionExecutionMetadataList: TypeAlias = list[
    "capo_iot.types.audit_mitigation_action_execution_metadata.AuditMitigationActionExecutionMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AuditMitigationActionExecutionMetadataList:
    import capo_iot.types.audit_mitigation_action_execution_metadata

    out: AuditMitigationActionExecutionMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot.types.audit_mitigation_action_execution_metadata._deserialize_json(
                item
            )
        )
    return out
