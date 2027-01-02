"""Generated from Smithy shape ``com.amazonaws.forecast#DescribeForecastExportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn


class DescribeForecastExportJobRequest(TypedDict, closed=True):
    forecast_export_job_arn: "capo_forecast.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the forecast export job.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeForecastExportJobRequest) -> dict:
    out: dict = {}
    out["ForecastExportJobArn"] = value["forecast_export_job_arn"]
    return out
