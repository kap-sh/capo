"""Generated from Smithy shape ``com.amazonaws.datapipeline#ParameterObjectList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_data_pipeline.types.parameter_object

ParameterObjectList: TypeAlias = list[
    "capo_data_pipeline.types.parameter_object.ParameterObject"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParameterObjectList) -> list:
    import capo_data_pipeline.types.parameter_object

    out: list = []
    for item in value:
        out.append(
            capo_data_pipeline.types.parameter_object._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ParameterObjectList:
    import capo_data_pipeline.types.parameter_object

    out: ParameterObjectList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_data_pipeline.types.parameter_object._deserialize_aws_json_1_1(item)
        )
    return out
