"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#RejectedRecords``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_write.types.rejected_record

RejectedRecords: TypeAlias = list[
    "capo_timestream_write.types.rejected_record.RejectedRecord"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RejectedRecords:
    import capo_timestream_write.types.rejected_record

    out: RejectedRecords = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_write.types.rejected_record._deserialize_aws_json_1_0(item)
        )
    return out
