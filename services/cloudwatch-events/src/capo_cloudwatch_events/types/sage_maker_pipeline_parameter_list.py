"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#SageMakerPipelineParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.sage_maker_pipeline_parameter

SageMakerPipelineParameterList: TypeAlias = list[
    "capo_cloudwatch_events.types.sage_maker_pipeline_parameter.SageMakerPipelineParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SageMakerPipelineParameterList) -> list:
    import capo_cloudwatch_events.types.sage_maker_pipeline_parameter

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_events.types.sage_maker_pipeline_parameter._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> SageMakerPipelineParameterList:
    import capo_cloudwatch_events.types.sage_maker_pipeline_parameter

    out: SageMakerPipelineParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.sage_maker_pipeline_parameter._deserialize_aws_json_1_1(
                item
            )
        )
    return out
