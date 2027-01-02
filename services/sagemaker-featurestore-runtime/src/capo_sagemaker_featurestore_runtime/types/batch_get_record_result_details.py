"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#BatchGetRecordResultDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_featurestore_runtime.types.batch_get_record_result_detail

BatchGetRecordResultDetails: TypeAlias = list[
    "capo_sagemaker_featurestore_runtime.types.batch_get_record_result_detail.BatchGetRecordResultDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetRecordResultDetails:
    import capo_sagemaker_featurestore_runtime.types.batch_get_record_result_detail

    out: BatchGetRecordResultDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker_featurestore_runtime.types.batch_get_record_result_detail._deserialize_json(
                item
            )
        )
    return out
