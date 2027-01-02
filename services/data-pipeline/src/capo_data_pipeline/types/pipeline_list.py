"""Generated from Smithy shape ``com.amazonaws.datapipeline#pipelineList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_data_pipeline.types.pipeline_id_name

pipelineList: TypeAlias = list[
    "capo_data_pipeline.types.pipeline_id_name.PipelineIdName"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> pipelineList:
    import capo_data_pipeline.types.pipeline_id_name

    out: pipelineList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_data_pipeline.types.pipeline_id_name._deserialize_aws_json_1_1(item)
        )
    return out
