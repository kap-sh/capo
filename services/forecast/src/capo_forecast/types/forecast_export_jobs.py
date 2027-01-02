"""Generated from Smithy shape ``com.amazonaws.forecast#ForecastExportJobs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.forecast_export_job_summary

ForecastExportJobs: TypeAlias = list[
    "capo_forecast.types.forecast_export_job_summary.ForecastExportJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ForecastExportJobs:
    import capo_forecast.types.forecast_export_job_summary

    out: ForecastExportJobs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.forecast_export_job_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
