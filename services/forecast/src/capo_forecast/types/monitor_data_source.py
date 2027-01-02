"""Generated from Smithy shape ``com.amazonaws.forecast#MonitorDataSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn


class MonitorDataSource(TypedDict, closed=True):
    dataset_import_job_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset import job used to import the data that initiated the monitor evaluation.</p>"""
    forecast_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the forecast the monitor used during the evaluation.</p>"""
    predictor_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the predictor resource you are monitoring.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MonitorDataSource:
    out: MonitorDataSource = {}  # type: ignore[typeddict-item]
    if data.get("DatasetImportJobArn") is not None:
        out["dataset_import_job_arn"] = data["DatasetImportJobArn"]
    if data.get("ForecastArn") is not None:
        out["forecast_arn"] = data["ForecastArn"]
    if data.get("PredictorArn") is not None:
        out["predictor_arn"] = data["PredictorArn"]
    return out
