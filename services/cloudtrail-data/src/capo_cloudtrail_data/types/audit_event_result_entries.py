"""Generated from Smithy shape ``com.amazonaws.cloudtraildata#AuditEventResultEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail_data.types.audit_event_result_entry

AuditEventResultEntries: TypeAlias = list[
    "capo_cloudtrail_data.types.audit_event_result_entry.AuditEventResultEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AuditEventResultEntries:
    import capo_cloudtrail_data.types.audit_event_result_entry

    out: AuditEventResultEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudtrail_data.types.audit_event_result_entry._deserialize_json(item)
        )
    return out
