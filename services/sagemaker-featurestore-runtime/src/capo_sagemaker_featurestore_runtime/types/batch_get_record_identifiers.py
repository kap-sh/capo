"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#BatchGetRecordIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_featurestore_runtime.types.batch_get_record_identifier

BatchGetRecordIdentifiers: TypeAlias = list[
    "capo_sagemaker_featurestore_runtime.types.batch_get_record_identifier.BatchGetRecordIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetRecordIdentifiers) -> list:
    import capo_sagemaker_featurestore_runtime.types.batch_get_record_identifier

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker_featurestore_runtime.types.batch_get_record_identifier._serialize_json(
                item
            )
        )
    return out
