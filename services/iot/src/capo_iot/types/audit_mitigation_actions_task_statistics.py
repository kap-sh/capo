"""Generated from Smithy shape ``com.amazonaws.iot#AuditMitigationActionsTaskStatistics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.audit_check_name
    import capo_iot.types.task_statistics_for_audit_check

AuditMitigationActionsTaskStatistics: TypeAlias = dict[
    "capo_iot.types.audit_check_name.AuditCheckName",
    "capo_iot.types.task_statistics_for_audit_check.TaskStatisticsForAuditCheck",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuditMitigationActionsTaskStatistics:
    out: AuditMitigationActionsTaskStatistics = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_iot.types.task_statistics_for_audit_check

        out[key] = capo_iot.types.task_statistics_for_audit_check._deserialize_json(
            value
        )
    return out
