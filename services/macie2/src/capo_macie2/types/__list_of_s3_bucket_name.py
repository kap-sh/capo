"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfS3BucketName``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.s3_bucket_name

__listOfS3BucketName: TypeAlias = list["capo_macie2.types.s3_bucket_name.S3BucketName"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfS3BucketName) -> list:
    return list(value)


def _deserialize_json(data: list) -> __listOfS3BucketName:
    return [item for item in data if item is not None]
