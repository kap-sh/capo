"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#MeasureValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_write.types.measure_value

MeasureValues: TypeAlias = list[
    "capo_timestream_write.types.measure_value.MeasureValue"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MeasureValues) -> list:
    import capo_timestream_write.types.measure_value

    out: list = []
    for item in value:
        out.append(
            capo_timestream_write.types.measure_value._serialize_aws_json_1_0(item)
        )
    return out
