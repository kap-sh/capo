"""Generated from Smithy shape ``com.amazonaws.sqs#BatchResultErrorEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sqs.types.batch_result_error_entry

BatchResultErrorEntryList: TypeAlias = list[
    "capo_sqs.types.batch_result_error_entry.BatchResultErrorEntry"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BatchResultErrorEntryList:
    import capo_sqs.types.batch_result_error_entry

    out: BatchResultErrorEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sqs.types.batch_result_error_entry._deserialize_aws_json_1_0(item)
        )
    return out
