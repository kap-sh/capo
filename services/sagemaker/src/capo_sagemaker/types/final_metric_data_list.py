"""Generated from Smithy shape ``com.amazonaws.sagemaker#FinalMetricDataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.metric_data

FinalMetricDataList: TypeAlias = list["capo_sagemaker.types.metric_data.MetricData"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FinalMetricDataList:
    import capo_sagemaker.types.metric_data

    out: FinalMetricDataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.metric_data._deserialize_aws_json_1_1(item))
    return out
