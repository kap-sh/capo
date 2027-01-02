"""Generated from Smithy shape ``com.amazonaws.glue#SparkPipelineInfoMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.spark_pipeline_info_key
    import capo_glue.types.spark_pipeline_info_value

SparkPipelineInfoMap: TypeAlias = dict[
    "capo_glue.types.spark_pipeline_info_key.SparkPipelineInfoKey",
    "capo_glue.types.spark_pipeline_info_value.SparkPipelineInfoValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: SparkPipelineInfoMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> SparkPipelineInfoMap:
    out: SparkPipelineInfoMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
