"""Generated from Smithy shape ``com.amazonaws.connectcases#AuditEventFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.audit_event_field

AuditEventFieldList: TypeAlias = list[
    "capo_connectcases.types.audit_event_field.AuditEventField | None"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AuditEventFieldList:
    import capo_connectcases.types.audit_event_field

    out: AuditEventFieldList = []
    for item in data:
        if item is None:
            out.append(None)
            continue
        out.append(capo_connectcases.types.audit_event_field._deserialize_json(item))
    return out
