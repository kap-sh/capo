"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#MixedMeasureMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_write.types.mixed_measure_mapping

MixedMeasureMappingList: TypeAlias = list[
    "capo_timestream_write.types.mixed_measure_mapping.MixedMeasureMapping"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MixedMeasureMappingList) -> list:
    import capo_timestream_write.types.mixed_measure_mapping

    out: list = []
    for item in value:
        out.append(
            capo_timestream_write.types.mixed_measure_mapping._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> MixedMeasureMappingList:
    import capo_timestream_write.types.mixed_measure_mapping

    out: MixedMeasureMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_write.types.mixed_measure_mapping._deserialize_aws_json_1_0(
                item
            )
        )
    return out
