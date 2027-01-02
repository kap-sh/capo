"""Generated from Smithy shape ``com.amazonaws.iot#TaskStatisticsForAuditCheck``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.canceled_findings_count
    import capo_iot.types.failed_findings_count
    import capo_iot.types.skipped_findings_count
    import capo_iot.types.succeeded_findings_count
    import capo_iot.types.total_findings_count


class TaskStatisticsForAuditCheck(TypedDict, closed=True):
    total_findings_count: NotRequired[
        "capo_iot.types.total_findings_count.TotalFindingsCount"
    ]
    """<p>The total number of findings to which a task is being applied.</p>"""
    failed_findings_count: NotRequired[
        "capo_iot.types.failed_findings_count.FailedFindingsCount"
    ]
    """<p>The number of findings for which at least one of the actions failed when applied.</p>"""
    succeeded_findings_count: NotRequired[
        "capo_iot.types.succeeded_findings_count.SucceededFindingsCount"
    ]
    """<p>The number of findings for which all mitigation actions succeeded when applied.</p>"""
    skipped_findings_count: NotRequired[
        "capo_iot.types.skipped_findings_count.SkippedFindingsCount"
    ]
    """<p>The number of findings skipped because of filter conditions provided in the parameters to the command.</p>"""
    canceled_findings_count: NotRequired[
        "capo_iot.types.canceled_findings_count.CanceledFindingsCount"
    ]
    """<p>The number of findings to which the mitigation action task was canceled when applied.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TaskStatisticsForAuditCheck:
    out: TaskStatisticsForAuditCheck = {}  # type: ignore[typeddict-item]
    if data.get("totalFindingsCount") is not None:
        out["total_findings_count"] = data["totalFindingsCount"]
    if data.get("failedFindingsCount") is not None:
        out["failed_findings_count"] = data["failedFindingsCount"]
    if data.get("succeededFindingsCount") is not None:
        out["succeeded_findings_count"] = data["succeededFindingsCount"]
    if data.get("skippedFindingsCount") is not None:
        out["skipped_findings_count"] = data["skippedFindingsCount"]
    if data.get("canceledFindingsCount") is not None:
        out["canceled_findings_count"] = data["canceledFindingsCount"]
    return out
