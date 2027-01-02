"""Generated from Smithy shape ``com.amazonaws.datapipeline#tagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_data_pipeline.types.tag

tagList: TypeAlias = list["capo_data_pipeline.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: tagList) -> list:
    import capo_data_pipeline.types.tag

    out: list = []
    for item in value:
        out.append(capo_data_pipeline.types.tag._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> tagList:
    import capo_data_pipeline.types.tag

    out: tagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_data_pipeline.types.tag._deserialize_aws_json_1_1(item))
    return out
