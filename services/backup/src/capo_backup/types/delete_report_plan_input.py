"""Generated from Smithy shape ``com.amazonaws.backup#DeleteReportPlanInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup.types.report_plan_name


class DeleteReportPlanInput(TypedDict, closed=True):
    report_plan_name: "capo_backup.types.report_plan_name.ReportPlanName"
    """<p>The unique name of a report plan.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteReportPlanInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteReportPlanInput:
    out: DeleteReportPlanInput = {}  # type: ignore[typeddict-item]
    if data.get("ReportPlanName") is not None:
        out["report_plan_name"] = data["ReportPlanName"]
    else:
        out["report_plan_name"] = ""
    return out
