"""Generated from Smithy shape ``com.amazonaws.backup#CreateReportPlanOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.report_plan_name
    import capo_backup.types.timestamp


class CreateReportPlanOutput(TypedDict, closed=True):
    report_plan_name: NotRequired["capo_backup.types.report_plan_name.ReportPlanName"]
    """<p>The unique name of the report plan.</p>"""
    report_plan_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type.</p>"""
    creation_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time a backup vault is created, in Unix format and Coordinated Universal Time (UTC). The value of <code>CreationTime</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateReportPlanOutput:
    out: CreateReportPlanOutput = {}  # type: ignore[typeddict-item]
    if data.get("ReportPlanName") is not None:
        out["report_plan_name"] = data["ReportPlanName"]
    if data.get("ReportPlanArn") is not None:
        out["report_plan_arn"] = data["ReportPlanArn"]
    if data.get("CreationTime") is not None:
        import capo_backup.types.timestamp

        out["creation_time"] = capo_backup.types.timestamp._deserialize_json(
            data["CreationTime"]
        )
    return out
