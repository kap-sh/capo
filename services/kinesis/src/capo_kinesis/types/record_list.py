"""Generated from Smithy shape ``com.amazonaws.kinesis#RecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.record

RecordList: TypeAlias = list["capo_kinesis.types.record.Record"]


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: list) -> RecordList:
    import capo_kinesis.types.record

    out: RecordList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kinesis.types.record.deserialize_aws_json_1_1(item))
    return out
