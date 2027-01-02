"""Generated from Smithy shape ``com.amazonaws.ecr#BatchedOperationLayerDigestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.batched_operation_layer_digest

BatchedOperationLayerDigestList: TypeAlias = list[
    "capo_ecr.types.batched_operation_layer_digest.BatchedOperationLayerDigest"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchedOperationLayerDigestList) -> list:
    return list(value)
