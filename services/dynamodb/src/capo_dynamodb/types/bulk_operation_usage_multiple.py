"""Generated from Smithy shape ``com.amazonaws.dynamodb#BulkOperationUsageMultiple``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.bulk_operation_usage

BulkOperationUsageMultiple: TypeAlias = list[
    "capo_dynamodb.types.bulk_operation_usage.BulkOperationUsage"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BulkOperationUsageMultiple:
    import capo_dynamodb.types.bulk_operation_usage

    out: BulkOperationUsageMultiple = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dynamodb.types.bulk_operation_usage._deserialize_aws_json_1_0(item)
        )
    return out
