"""Generated from Smithy shape ``com.amazonaws.costexplorer#ForecastResultsByTime``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.forecast_result

ForecastResultsByTime: TypeAlias = list[
    "capo_cost_explorer.types.forecast_result.ForecastResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ForecastResultsByTime:
    import capo_cost_explorer.types.forecast_result

    out: ForecastResultsByTime = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.forecast_result._deserialize_aws_json_1_1(item)
        )
    return out
