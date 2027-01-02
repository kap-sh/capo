"""Generated from Smithy shape ``com.amazonaws.datapipeline#PipelineObjectMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_data_pipeline.types.id
    import capo_data_pipeline.types.pipeline_object

PipelineObjectMap: TypeAlias = dict[
    "capo_data_pipeline.types.id.id",
    "capo_data_pipeline.types.pipeline_object.PipelineObject",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PipelineObjectMap:
    out: PipelineObjectMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_data_pipeline.types.pipeline_object

        out[key] = capo_data_pipeline.types.pipeline_object._deserialize_aws_json_1_1(
            value
        )
    return out
