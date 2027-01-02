"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentReportConfigurationDataSources``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_report_configuration_cloud_watch_dashboard_list


class ExperimentReportConfigurationDataSources(TypedDict, closed=True):
    cloud_watch_dashboards: NotRequired[
        "capo_fis.types.experiment_report_configuration_cloud_watch_dashboard_list.ExperimentReportConfigurationCloudWatchDashboardList"
    ]
    """<p>The CloudWatch dashboards to include as data sources in the experiment report.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentReportConfigurationDataSources:
    out: ExperimentReportConfigurationDataSources = {}  # type: ignore[typeddict-item]
    if data.get("cloudWatchDashboards") is not None:
        import capo_fis.types.experiment_report_configuration_cloud_watch_dashboard_list

        out["cloud_watch_dashboards"] = (
            capo_fis.types.experiment_report_configuration_cloud_watch_dashboard_list._deserialize_json(
                data["cloudWatchDashboards"]
            )
        )
    return out
