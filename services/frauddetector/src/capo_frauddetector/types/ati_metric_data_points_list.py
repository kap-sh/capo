"""Generated from Smithy shape ``com.amazonaws.frauddetector#ATIMetricDataPointsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.ati_metric_data_point

ATIMetricDataPointsList: TypeAlias = list[
    "capo_frauddetector.types.ati_metric_data_point.ATIMetricDataPoint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ATIMetricDataPointsList:
    import capo_frauddetector.types.ati_metric_data_point

    out: ATIMetricDataPointsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.ati_metric_data_point._deserialize_aws_json_1_1(
                item
            )
        )
    return out
