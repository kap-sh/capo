"""Generated from Smithy shape ``com.amazonaws.forecast#CreateWhatIfForecastResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.long_arn


class CreateWhatIfForecastResponse(TypedDict, closed=True):
    what_if_forecast_arn: NotRequired["capo_forecast.types.long_arn.LongArn"]
    """<p>The Amazon Resource Name (ARN) of the what-if forecast.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateWhatIfForecastResponse:
    out: CreateWhatIfForecastResponse = {}  # type: ignore[typeddict-item]
    if data.get("WhatIfForecastArn") is not None:
        out["what_if_forecast_arn"] = data["WhatIfForecastArn"]
    return out
