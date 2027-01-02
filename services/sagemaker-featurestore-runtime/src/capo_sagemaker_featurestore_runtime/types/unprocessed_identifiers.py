"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#UnprocessedIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_featurestore_runtime.types.batch_get_record_identifier

UnprocessedIdentifiers: TypeAlias = list[
    "capo_sagemaker_featurestore_runtime.types.batch_get_record_identifier.BatchGetRecordIdentifier"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedIdentifiers:
    import capo_sagemaker_featurestore_runtime.types.batch_get_record_identifier

    out: UnprocessedIdentifiers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker_featurestore_runtime.types.batch_get_record_identifier._deserialize_json(
                item
            )
        )
    return out
