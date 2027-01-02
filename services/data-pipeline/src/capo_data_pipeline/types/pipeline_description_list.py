"""Generated from Smithy shape ``com.amazonaws.datapipeline#PipelineDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_data_pipeline.types.pipeline_description

PipelineDescriptionList: TypeAlias = list[
    "capo_data_pipeline.types.pipeline_description.PipelineDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PipelineDescriptionList:
    import capo_data_pipeline.types.pipeline_description

    out: PipelineDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_data_pipeline.types.pipeline_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
