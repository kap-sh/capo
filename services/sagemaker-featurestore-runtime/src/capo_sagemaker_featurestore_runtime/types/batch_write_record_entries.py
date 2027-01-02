"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#BatchWriteRecordEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_featurestore_runtime.types.batch_write_record_entry

BatchWriteRecordEntries: TypeAlias = list[
    "capo_sagemaker_featurestore_runtime.types.batch_write_record_entry.BatchWriteRecordEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchWriteRecordEntries) -> list:
    import capo_sagemaker_featurestore_runtime.types.batch_write_record_entry

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker_featurestore_runtime.types.batch_write_record_entry._serialize_json(
                item
            )
        )
    return out
