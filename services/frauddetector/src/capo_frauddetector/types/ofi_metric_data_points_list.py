"""Generated from Smithy shape ``com.amazonaws.frauddetector#OFIMetricDataPointsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.ofi_metric_data_point

OFIMetricDataPointsList: TypeAlias = list[
    "capo_frauddetector.types.ofi_metric_data_point.OFIMetricDataPoint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OFIMetricDataPointsList:
    import capo_frauddetector.types.ofi_metric_data_point

    out: OFIMetricDataPointsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.ofi_metric_data_point._deserialize_aws_json_1_1(
                item
            )
        )
    return out
