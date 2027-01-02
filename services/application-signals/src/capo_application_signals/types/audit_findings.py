"""Generated from Smithy shape ``com.amazonaws.applicationsignals#AuditFindings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.audit_finding

AuditFindings: TypeAlias = list[
    "capo_application_signals.types.audit_finding.AuditFinding"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AuditFindings:
    import capo_application_signals.types.audit_finding

    out: AuditFindings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_application_signals.types.audit_finding._deserialize_json(item))
    return out
