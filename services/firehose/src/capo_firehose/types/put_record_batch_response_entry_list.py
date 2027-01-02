"""Generated from Smithy shape ``com.amazonaws.firehose#PutRecordBatchResponseEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.put_record_batch_response_entry

PutRecordBatchResponseEntryList: TypeAlias = list[
    "capo_firehose.types.put_record_batch_response_entry.PutRecordBatchResponseEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PutRecordBatchResponseEntryList:
    import capo_firehose.types.put_record_batch_response_entry

    out: PutRecordBatchResponseEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_firehose.types.put_record_batch_response_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out
