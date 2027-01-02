"""Generated from Smithy shape ``com.amazonaws.iot#AuditTaskMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.audit_task_metadata

AuditTaskMetadataList: TypeAlias = list[
    "capo_iot.types.audit_task_metadata.AuditTaskMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AuditTaskMetadataList:
    import capo_iot.types.audit_task_metadata

    out: AuditTaskMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.audit_task_metadata._deserialize_json(item))
    return out
