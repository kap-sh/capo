"""Generated from Smithy shape ``com.amazonaws.iot#AuditMitigationActionsTaskMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.audit_mitigation_actions_task_metadata

AuditMitigationActionsTaskMetadataList: TypeAlias = list[
    "capo_iot.types.audit_mitigation_actions_task_metadata.AuditMitigationActionsTaskMetadata"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AuditMitigationActionsTaskMetadataList:
    import capo_iot.types.audit_mitigation_actions_task_metadata

    out: AuditMitigationActionsTaskMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot.types.audit_mitigation_actions_task_metadata.deserialize_json(item)
        )
    return out
