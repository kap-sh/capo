"""Generated from Smithy shape ``com.amazonaws.timestreamquery#MultiMeasureAttributeMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_query.types.multi_measure_attribute_mapping

MultiMeasureAttributeMappingList: TypeAlias = list[
    "capo_timestream_query.types.multi_measure_attribute_mapping.MultiMeasureAttributeMapping"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MultiMeasureAttributeMappingList) -> list:
    import capo_timestream_query.types.multi_measure_attribute_mapping

    out: list = []
    for item in value:
        out.append(
            capo_timestream_query.types.multi_measure_attribute_mapping._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> MultiMeasureAttributeMappingList:
    import capo_timestream_query.types.multi_measure_attribute_mapping

    out: MultiMeasureAttributeMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_query.types.multi_measure_attribute_mapping._deserialize_aws_json_1_0(
                item
            )
        )
    return out
