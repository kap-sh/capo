"""Generated from Smithy shape ``com.amazonaws.fis#ReportConfigurationCloudWatchDashboardInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.report_configuration_cloud_watch_dashboard_input

ReportConfigurationCloudWatchDashboardInputList: TypeAlias = list[
    "capo_fis.types.report_configuration_cloud_watch_dashboard_input.ReportConfigurationCloudWatchDashboardInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReportConfigurationCloudWatchDashboardInputList) -> list:
    import capo_fis.types.report_configuration_cloud_watch_dashboard_input

    out: list = []
    for item in value:
        out.append(
            capo_fis.types.report_configuration_cloud_watch_dashboard_input._serialize_json(
                item
            )
        )
    return out
