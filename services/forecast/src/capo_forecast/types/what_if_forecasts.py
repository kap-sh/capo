"""Generated from Smithy shape ``com.amazonaws.forecast#WhatIfForecasts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.what_if_forecast_summary

WhatIfForecasts: TypeAlias = list[
    "capo_forecast.types.what_if_forecast_summary.WhatIfForecastSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WhatIfForecasts:
    import capo_forecast.types.what_if_forecast_summary

    out: WhatIfForecasts = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.what_if_forecast_summary._deserialize_aws_json_1_1(item)
        )
    return out
