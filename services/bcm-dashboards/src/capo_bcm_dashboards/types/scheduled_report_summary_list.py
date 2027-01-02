"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#ScheduledReportSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.scheduled_report_summary

ScheduledReportSummaryList: TypeAlias = list[
    "capo_bcm_dashboards.types.scheduled_report_summary.ScheduledReportSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ScheduledReportSummaryList:
    import capo_bcm_dashboards.types.scheduled_report_summary

    out: ScheduledReportSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_dashboards.types.scheduled_report_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
