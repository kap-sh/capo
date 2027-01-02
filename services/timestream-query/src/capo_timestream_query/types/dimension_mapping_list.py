"""Generated from Smithy shape ``com.amazonaws.timestreamquery#DimensionMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_query.types.dimension_mapping

DimensionMappingList: TypeAlias = list[
    "capo_timestream_query.types.dimension_mapping.DimensionMapping"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DimensionMappingList) -> list:
    import capo_timestream_query.types.dimension_mapping

    out: list = []
    for item in value:
        out.append(
            capo_timestream_query.types.dimension_mapping._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> DimensionMappingList:
    import capo_timestream_query.types.dimension_mapping

    out: DimensionMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_query.types.dimension_mapping._deserialize_aws_json_1_0(
                item
            )
        )
    return out
