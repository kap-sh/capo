"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#Records``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_write.types.record

Records: TypeAlias = list["capo_timestream_write.types.record.Record"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Records) -> list:
    import capo_timestream_write.types.record

    out: list = []
    for item in value:
        out.append(capo_timestream_write.types.record._serialize_aws_json_1_0(item))
    return out
