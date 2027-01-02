"""Generated from Smithy shape ``com.amazonaws.backup#ReportPlanList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.report_plan

ReportPlanList: TypeAlias = list["capo_backup.types.report_plan.ReportPlan"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReportPlanList:
    import capo_backup.types.report_plan

    out: ReportPlanList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.report_plan._deserialize_json(item))
    return out
