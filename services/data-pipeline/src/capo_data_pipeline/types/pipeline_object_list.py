"""Generated from Smithy shape ``com.amazonaws.datapipeline#PipelineObjectList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_data_pipeline.types.pipeline_object

PipelineObjectList: TypeAlias = list[
    "capo_data_pipeline.types.pipeline_object.PipelineObject"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PipelineObjectList) -> list:
    import capo_data_pipeline.types.pipeline_object

    out: list = []
    for item in value:
        out.append(
            capo_data_pipeline.types.pipeline_object._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> PipelineObjectList:
    import capo_data_pipeline.types.pipeline_object

    out: PipelineObjectList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_data_pipeline.types.pipeline_object._deserialize_aws_json_1_1(item)
        )
    return out
