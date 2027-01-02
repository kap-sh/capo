"""Generated from Smithy shape ``com.amazonaws.iot#ScheduledAuditMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.scheduled_audit_metadata

ScheduledAuditMetadataList: TypeAlias = list[
    "capo_iot.types.scheduled_audit_metadata.ScheduledAuditMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScheduledAuditMetadataList:
    import capo_iot.types.scheduled_audit_metadata

    out: ScheduledAuditMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.scheduled_audit_metadata._deserialize_json(item))
    return out
