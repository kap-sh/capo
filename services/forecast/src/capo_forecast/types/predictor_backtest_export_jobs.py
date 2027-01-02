"""Generated from Smithy shape ``com.amazonaws.forecast#PredictorBacktestExportJobs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.predictor_backtest_export_job_summary

PredictorBacktestExportJobs: TypeAlias = list[
    "capo_forecast.types.predictor_backtest_export_job_summary.PredictorBacktestExportJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PredictorBacktestExportJobs:
    import capo_forecast.types.predictor_backtest_export_job_summary

    out: PredictorBacktestExportJobs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.predictor_backtest_export_job_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
