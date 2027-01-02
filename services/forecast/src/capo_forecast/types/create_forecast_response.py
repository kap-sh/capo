"""Generated from Smithy shape ``com.amazonaws.forecast#CreateForecastResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn


class CreateForecastResponse(TypedDict, closed=True):
    forecast_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the forecast.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateForecastResponse:
    out: CreateForecastResponse = {}  # type: ignore[typeddict-item]
    if data.get("ForecastArn") is not None:
        out["forecast_arn"] = data["ForecastArn"]
    return out
