"""Generated from Smithy shape ``com.amazonaws.iot#AuditSuppressionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.audit_suppression

AuditSuppressionList: TypeAlias = list[
    "capo_iot.types.audit_suppression.AuditSuppression"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AuditSuppressionList:
    import capo_iot.types.audit_suppression

    out: AuditSuppressionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.audit_suppression.deserialize_json(item))
    return out
