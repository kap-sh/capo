"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#BulkOperationType``."""

from typing import Literal, TypeAlias, cast

"""The operation a bulk job performs on each record, determined by the template the partner uploads: BULK_CREATE creates new records, BULK_UPDATE updates existing ones."""
BulkOperationType: TypeAlias = Literal[
    "BULK_CREATE",
    "BULK_UPDATE",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BulkOperationType) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> BulkOperationType:
    return cast(BulkOperationType, data)
