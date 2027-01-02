"""Generated from Smithy shape ``com.amazonaws.sagemaker#MetricDataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.metric_datum

MetricDataList: TypeAlias = list["capo_sagemaker.types.metric_datum.MetricDatum"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MetricDataList:
    import capo_sagemaker.types.metric_datum

    out: MetricDataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.metric_datum._deserialize_aws_json_1_1(item))
    return out
