"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#DimensionMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_write.types.dimension_mapping

DimensionMappings: TypeAlias = list[
    "capo_timestream_write.types.dimension_mapping.DimensionMapping"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DimensionMappings) -> list:
    import capo_timestream_write.types.dimension_mapping

    out: list = []
    for item in value:
        out.append(
            capo_timestream_write.types.dimension_mapping._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> DimensionMappings:
    import capo_timestream_write.types.dimension_mapping

    out: DimensionMappings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_write.types.dimension_mapping._deserialize_aws_json_1_0(
                item
            )
        )
    return out
