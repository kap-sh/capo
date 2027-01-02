"""Generated from Smithy shape ``com.amazonaws.backup#ListReportPlansOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.report_plan_list
    import capo_backup.types.string


class ListReportPlansOutput(TypedDict, closed=True):
    report_plans: NotRequired["capo_backup.types.report_plan_list.ReportPlanList"]
    """<p>The report plans with detailed information for each plan. This information includes the Amazon Resource Name (ARN), report plan name, description, settings, delivery channel, deployment status, creation time, and last times the report plan attempted to and successfully ran.</p>"""
    next_token: NotRequired["capo_backup.types.string.string"]
    """<p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListReportPlansOutput:
    out: ListReportPlansOutput = {}  # type: ignore[typeddict-item]
    if data.get("ReportPlans") is not None:
        import capo_backup.types.report_plan_list

        out["report_plans"] = capo_backup.types.report_plan_list._deserialize_json(
            data["ReportPlans"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
