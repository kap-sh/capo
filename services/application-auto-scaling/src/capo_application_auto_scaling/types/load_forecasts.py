"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#LoadForecasts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.load_forecast

LoadForecasts: TypeAlias = list[
    "capo_application_auto_scaling.types.load_forecast.LoadForecast"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LoadForecasts:
    import capo_application_auto_scaling.types.load_forecast

    out: LoadForecasts = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_auto_scaling.types.load_forecast._deserialize_aws_json_1_1(
                item
            )
        )
    return out
