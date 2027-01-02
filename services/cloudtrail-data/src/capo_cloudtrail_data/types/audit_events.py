"""Generated from Smithy shape ``com.amazonaws.cloudtraildata#AuditEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail_data.types.audit_event

AuditEvents: TypeAlias = list["capo_cloudtrail_data.types.audit_event.AuditEvent"]


# --- restJson1 ser/de ---
def _serialize_json(value: AuditEvents) -> list:
    import capo_cloudtrail_data.types.audit_event

    out: list = []
    for item in value:
        out.append(capo_cloudtrail_data.types.audit_event._serialize_json(item))
    return out
