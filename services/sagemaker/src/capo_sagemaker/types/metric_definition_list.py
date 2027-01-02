"""Generated from Smithy shape ``com.amazonaws.sagemaker#MetricDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.metric_definition

MetricDefinitionList: TypeAlias = list[
    "capo_sagemaker.types.metric_definition.MetricDefinition"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MetricDefinitionList) -> list:
    import capo_sagemaker.types.metric_definition

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.metric_definition._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> MetricDefinitionList:
    import capo_sagemaker.types.metric_definition

    out: MetricDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.metric_definition._deserialize_aws_json_1_1(item)
        )
    return out
