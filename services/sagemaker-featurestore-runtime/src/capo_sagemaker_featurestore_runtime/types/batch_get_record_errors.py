"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#BatchGetRecordErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_featurestore_runtime.types.batch_get_record_error

BatchGetRecordErrors: TypeAlias = list[
    "capo_sagemaker_featurestore_runtime.types.batch_get_record_error.BatchGetRecordError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetRecordErrors:
    import capo_sagemaker_featurestore_runtime.types.batch_get_record_error

    out: BatchGetRecordErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker_featurestore_runtime.types.batch_get_record_error._deserialize_json(
                item
            )
        )
    return out
