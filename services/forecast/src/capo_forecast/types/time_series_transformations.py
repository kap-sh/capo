"""Generated from Smithy shape ``com.amazonaws.forecast#TimeSeriesTransformations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.time_series_transformation

TimeSeriesTransformations: TypeAlias = list[
    "capo_forecast.types.time_series_transformation.TimeSeriesTransformation"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TimeSeriesTransformations) -> list:
    import capo_forecast.types.time_series_transformation

    out: list = []
    for item in value:
        out.append(
            capo_forecast.types.time_series_transformation._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> TimeSeriesTransformations:
    import capo_forecast.types.time_series_transformation

    out: TimeSeriesTransformations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.time_series_transformation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
