"""Generated from Smithy shape ``com.amazonaws.s3tables#TableBucketARNList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.table_bucket_arn

TableBucketARNList: TypeAlias = list[
    "capo_s3tables.types.table_bucket_arn.TableBucketARN"
]


# --- restJson1 ser/de ---
def serialize_json(value: TableBucketARNList) -> list:
    return list(value)


def deserialize_json(data: list) -> TableBucketARNList:
    return [item for item in data if item is not None]
