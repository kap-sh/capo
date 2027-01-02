"""Generated from Smithy shape ``com.amazonaws.forecastquery#TimeSeries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecastquery.types.data_point

TimeSeries: TypeAlias = list["capo_forecastquery.types.data_point.DataPoint"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TimeSeries:
    import capo_forecastquery.types.data_point

    out: TimeSeries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_forecastquery.types.data_point._deserialize_aws_json_1_1(item))
    return out
