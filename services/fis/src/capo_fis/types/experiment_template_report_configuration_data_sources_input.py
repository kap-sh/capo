"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateReportConfigurationDataSourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.report_configuration_cloud_watch_dashboard_input_list


class ExperimentTemplateReportConfigurationDataSourcesInput(TypedDict, closed=True):
    cloud_watch_dashboards: NotRequired[
        "capo_fis.types.report_configuration_cloud_watch_dashboard_input_list.ReportConfigurationCloudWatchDashboardInputList"
    ]
    """<p>The CloudWatch dashboards to include as data sources in the experiment report.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: ExperimentTemplateReportConfigurationDataSourcesInput,
) -> dict:
    out: dict = {}
    if "cloud_watch_dashboards" in value:
        import capo_fis.types.report_configuration_cloud_watch_dashboard_input_list

        out["cloudWatchDashboards"] = (
            capo_fis.types.report_configuration_cloud_watch_dashboard_input_list._serialize_json(
                value["cloud_watch_dashboards"]
            )
        )
    return out
