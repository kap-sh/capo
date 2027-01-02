"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#GetScheduledReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.scheduled_report_arn


class GetScheduledReportRequest(TypedDict, closed=True):
    arn: "capo_bcm_dashboards.types.scheduled_report_arn.ScheduledReportArn"
    """<p>The ARN of the scheduled report to retrieve.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetScheduledReportRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
