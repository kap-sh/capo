"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateReportConfigurationCloudWatchDashboard``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.report_configuration_cloud_watch_dashboard_identifier


class ExperimentTemplateReportConfigurationCloudWatchDashboard(TypedDict, closed=True):
    dashboard_identifier: NotRequired[
        "capo_fis.types.report_configuration_cloud_watch_dashboard_identifier.ReportConfigurationCloudWatchDashboardIdentifier"
    ]
    """<p>The Amazon Resource Name (ARN) of the CloudWatch dashboard to include in the experiment report.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> ExperimentTemplateReportConfigurationCloudWatchDashboard:
    out: ExperimentTemplateReportConfigurationCloudWatchDashboard = {}  # type: ignore[typeddict-item]
    if data.get("dashboardIdentifier") is not None:
        out["dashboard_identifier"] = data["dashboardIdentifier"]
    return out
