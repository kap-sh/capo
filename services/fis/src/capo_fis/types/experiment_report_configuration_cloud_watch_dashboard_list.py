"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentReportConfigurationCloudWatchDashboardList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_report_configuration_cloud_watch_dashboard

ExperimentReportConfigurationCloudWatchDashboardList: TypeAlias = list[
    "capo_fis.types.experiment_report_configuration_cloud_watch_dashboard.ExperimentReportConfigurationCloudWatchDashboard"
]


# --- restJson1 ser/de ---
def _deserialize_json(
    data: list,
) -> ExperimentReportConfigurationCloudWatchDashboardList:
    import capo_fis.types.experiment_report_configuration_cloud_watch_dashboard

    out: ExperimentReportConfigurationCloudWatchDashboardList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fis.types.experiment_report_configuration_cloud_watch_dashboard._deserialize_json(
                item
            )
        )
    return out
