"""Generated from Smithy shape ``com.amazonaws.frauddetector#TFIMetricDataPointsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.tfi_metric_data_point

TFIMetricDataPointsList: TypeAlias = list[
    "capo_frauddetector.types.tfi_metric_data_point.TFIMetricDataPoint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TFIMetricDataPointsList:
    import capo_frauddetector.types.tfi_metric_data_point

    out: TFIMetricDataPointsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.tfi_metric_data_point._deserialize_aws_json_1_1(
                item
            )
        )
    return out
