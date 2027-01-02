"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#GetScheduledReportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bcm_dashboards.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.scheduled_report


class GetScheduledReportResponse(TypedDict, closed=True):
    scheduled_report: "capo_bcm_dashboards.types.scheduled_report.ScheduledReport"
    """<p>The scheduled report configuration and metadata.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetScheduledReportResponse:
    out: GetScheduledReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("scheduledReport") is not None:
        import capo_bcm_dashboards.types.scheduled_report

        out["scheduled_report"] = (
            capo_bcm_dashboards.types.scheduled_report._deserialize_aws_json_1_0(
                data["scheduledReport"]
            )
        )
    else:
        raise DeserializationError(
            "GetScheduledReportResponse.scheduled_report required"
        )
    return out
