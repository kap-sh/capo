"""Generated from Smithy shape ``com.amazonaws.forecast#CreatePredictorBacktestExportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn


class CreatePredictorBacktestExportJobResponse(TypedDict, closed=True):
    predictor_backtest_export_job_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the predictor backtest export job that you want to export.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreatePredictorBacktestExportJobResponse:
    out: CreatePredictorBacktestExportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("PredictorBacktestExportJobArn") is not None:
        out["predictor_backtest_export_job_arn"] = data["PredictorBacktestExportJobArn"]
    return out
